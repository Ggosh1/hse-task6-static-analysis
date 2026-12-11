import base64
import binascii
from struct import Struct, error as StructError
from typing import ClassVar


# ObjectOutputStream descriptors for Java's boxed primitive values.
_JAVA_HEADER = b"\xac\xed\x00\x05sr"
_JAVA_NUMBER = (
    b"xr\x00\x10java.lang.Number\x86\xac\x95\x1d\x0b\x94\xe0\x8b\x02\x00\x00xp"
)


def _number_prefix(name: bytes, serial_uid: str, field_type: bytes) -> bytes:
    class_name = b"java.lang." + name
    return (
        _JAVA_HEADER
        + len(class_name).to_bytes(2, "big")
        + class_name
        + bytes.fromhex(serial_uid)
        + b"\x02\x00\x01"
        + field_type
        + b"\x00\x05value"
        + _JAVA_NUMBER
    )


_JAVA_LONG = _number_prefix(b"Long", "3b8be490cc8f23df", b"J")
_JAVA_DOUBLE = _number_prefix(b"Double", "80b3c24a296bfb04", b"D")
_JAVA_BOOLEAN = bytes.fromhex(
    "aced0005737200116a6176612e6c616e672e426f6f6c65616e"
    "cd207280d59cfaee0200015a000576616c75657870"
)
_JAVA_LONG_VALUE = Struct(">q")
_JAVA_DOUBLE_VALUE = Struct(">d")
_JAVA_BOOLEAN_VALUE = Struct(">?")
_JAVA_WRAPPERS = {
    _JAVA_LONG: _JAVA_LONG_VALUE,
    _JAVA_DOUBLE: _JAVA_DOUBLE_VALUE,
    _JAVA_BOOLEAN: _JAVA_BOOLEAN_VALUE,
    _number_prefix(b"Integer", "12e2a0a4f7818738", b"I"): Struct(">i"),
    _number_prefix(b"Float", "daedc9a2db3cf0ec", b"F"): Struct(">f"),
    _number_prefix(b"Short", "684d37133460da52", b"S"): Struct(">h"),
    _number_prefix(b"Byte", "9c4e6084ee50f51c", b"B"): Struct(">b"),
}
_JAVA_ENCODERS: dict[type, tuple[bytes, Struct]] = {
    int: (_JAVA_LONG, _JAVA_LONG_VALUE),
    float: (_JAVA_DOUBLE, _JAVA_DOUBLE_VALUE),
    bool: (_JAVA_BOOLEAN, _JAVA_BOOLEAN_VALUE),
}
_MAX_BINARY_BODY = 4 * (
    (max(len(key) + fmt.size for key, fmt in _JAVA_WRAPPERS.items()) + 2) // 3
)


class OperationResponse:
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    NOT_LOGGED_RESPONSE: ClassVar["OperationResponse"]
    INCORRECT_SESSION_RESPONSE: ClassVar["OperationResponse"]
    CONNECTION_ERROR_RESPONSE: ClassVar["OperationResponse"]

    def __init__(self, code: int, body: object = None):
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        code = str(self.code)
        if self.body is None:
            return code
        if isinstance(self.body, str):
            return f"{code}|1|{self.body}"
        if isinstance(self.body, OperationResponse):
            return f"{code}|3|{self.body.to_result_string()}"
        return f"{code}|2|{self._response_to_string(self.body)}"

    @classmethod
    def from_string(cls, string: str) -> "OperationResponse":
        try:
            code, separator, body = string.partition("|")
            response_code = int(code)
            if response_code < 0:
                raise ValueError("Negative response code")
            if not separator:
                return cls(response_code)

            mode, separator, payload = body.partition("|")
            if not separator:
                raise ValueError("Missing response mode separator")
            return cls(response_code, cls._parse_body(mode, payload))
        except (ValueError, StructError, RecursionError):
            return cls(cls.UNDEFINED_ERROR, string)

    @classmethod
    def _parse_body(cls, mode: str, payload: str) -> object:
        if mode == "1":
            return payload
        if mode == "2":
            return cls._response_from_string(payload)
        if mode == "3":
            return cls.from_string(payload)
        raise ValueError("Unknown response mode")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        message = self.code_to_error_message(self.code)
        if self.body is None:
            return message
        return f"{message}[{self.body}]"

    @staticmethod
    def _response_to_string(value: object) -> str:
        encoder = _JAVA_ENCODERS.get(type(value))
        if encoder is None:
            raise ValueError(f"Unsupported response body type: {type(value).__name__}")
        prefix, layout = encoder
        return base64.b64encode(prefix + layout.pack(value)).decode("ascii")

    @staticmethod
    def _response_from_string(string: str) -> int | float | bool:
        if len(string) > _MAX_BINARY_BODY:
            raise ValueError("Invalid length for a boxed Java value")
        try:
            data = base64.b64decode(string, validate=True)
        except binascii.Error as error:
            raise ValueError("Invalid base64 response body") from error

        for prefix, layout in _JAVA_WRAPPERS.items():
            if len(data) == len(prefix) + layout.size and data.startswith(prefix):
                return layout.unpack_from(data, len(prefix))[0]
        raise ValueError("Unsupported boxed Java value")


OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
