import base64
from unittest.mock import create_autospec, patch

import pytest
import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client


@pytest.mark.parametrize(
    ("java_hex", "value"),
    [
        (
            "aced00057372000e6a6176612e6c616e672e4c6f6e673b8be490cc8f23df020001"
            "4a000576616c7565787200106a6176612e6c616e672e4e756d62657286ac951d0b94"
            "e08b02000078700000000000000007",
            7,
        ),
        (
            "aced0005737200106a6176612e6c616e672e446f75626c6580b3c24a296bfb040200"
            "0144000576616c7565787200106a6176612e6c616e672e4e756d62657286ac951d0b"
            "94e08b0200007870401e000000000000",
            7.5,
        ),
    ],
)
def test_boxed_java_response_round_trip(java_hex, value):
    wire = "0|2|" + base64.b64encode(bytes.fromhex(java_hex)).decode("ascii")
    result = OperationResponse.from_string(wire)
    assert result.code == OperationResponse.SUCCEED
    assert type(result.body) is type(value)
    assert result.body == value
    assert (
        OperationResponse(OperationResponse.SUCCEED, value).to_result_string() == wire
    )


def test_nested_response_preserves_text_and_displays_message():
    inner = OperationResponse(OperationResponse.UNDEFINED_ERROR, "detail|more")
    result = OperationResponse(OperationResponse.INCORRECT_RESPONSE, inner)
    decoded = OperationResponse.from_string(result.to_result_string())
    assert decoded.code == OperationResponse.INCORRECT_RESPONSE
    assert str(decoded) == "INCORRECT RESPONCE[UNDEFINED ERROR[detail|more]]"


def test_invalid_binary_body_becomes_error_response():
    result = OperationResponse.from_string("0|2|bad base64")
    assert result.code == OperationResponse.UNDEFINED_ERROR


@pytest.mark.parametrize("operation", ["deposit", "withdraw"])
def test_account_post_preserves_tls_and_has_timeout(operation):
    api = ApiClient("https://bank.example/")
    with patch("ru.hse.client.ApiClient.requests.post", autospec=True) as post:
        post.return_value.text = "0"
        result = getattr(api, operation)("name", 10, 7.5)

    assert result.code == OperationResponse.SUCCEED
    assert post.call_args.args == (f"https://bank.example/account/{operation}",)
    assert post.call_args.kwargs["json"] == {
        "login": "name",
        "session": 10,
        "amount": 7.5,
    }
    assert all(value > 0 for value in post.call_args.kwargs["timeout"])
    assert post.call_args.kwargs.get("verify", True) is True


def test_http_timeout_becomes_connection_error():
    with patch(
        "ru.hse.client.ApiClient.requests.post",
        side_effect=requests.Timeout("timed out"),
    ):
        result = ApiClient("https://bank.example").get_balance("name", 10)
    assert result.code == OperationResponse.CONNECTION_ERROR


def test_zero_session_is_valid_for_registration_and_logout():
    auth = create_autospec(IAuthorizationSource, instance=True)
    data = create_autospec(IAccountDataSource, instance=True)
    auth.register.return_value = OperationResponse(OperationResponse.SUCCEED, 0)
    auth.logout.return_value = OperationResponse(OperationResponse.SUCCEED)
    client = Client(auth, data)

    account = client.register("demo", "sample")
    assert account is not None
    assert account.active_session == 0
    assert client.logout(account)
    auth.logout.assert_called_once_with("demo", 0)
