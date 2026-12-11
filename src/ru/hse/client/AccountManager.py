from collections import deque
from threading import Lock
from collections.abc import Callable

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse


class AccountManager:
    server_auth_data: IAuthorizationSource
    server_accounts_data: IAccountDataSource

    def __init__(
        self,
        serv: IAuthorizationSource | None,
        server_accounts_data: IAccountDataSource | None,
    ):
        self.exceptions_list: deque[OperationException] = deque()
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}
        self.init(serv, server_accounts_data)

    @staticmethod
    def get_encoded_password(password: str | None = None) -> str | None:
        if not password:
            return None
        return f"encoded_{password}"

    def init(
        self,
        auth_source: IAuthorizationSource | None,
        data_source: IAccountDataSource | None,
    ) -> None:
        if hasattr(self, "server_auth_data"):
            raise OperationException(
                OperationResponse(OperationResponse.ALREADY_INITIATED)
            )
        if not auth_source or not data_source:
            raise OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))

        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    def register(self, login: str | None, password: str | None) -> Account | None:
        return self._authenticate(login, password, self.call_register, registering=True)

    def login(self, login: str | None, password: str | None) -> Account | None:
        return self._authenticate(login, password, self.call_login, registering=False)

    def _authenticate(
        self,
        login: str | None,
        password: str | None,
        authenticate: Callable[[str, str], OperationResponse],
        *,
        registering: bool,
    ) -> Account | None:
        encoded_password = self.get_encoded_password(password)
        if not login or encoded_password is None:
            self._record_response(OperationResponse(OperationResponse.NULL_ARGUMENT))
            return None

        with self.accounts_lock:
            active_account = self.active_accounts.get(login)
            if active_account is not None:
                self._record_duplicate(active_account, registering)
                return None

            response = authenticate(login, encoded_password)
            if response.code == OperationResponse.SUCCEED:
                account = response.body
                if isinstance(account, Account):
                    self.active_accounts[login] = account
                    return account
                response = OperationResponse(
                    OperationResponse.INCORRECT_RESPONSE, response
                )

            self._record_response(response)
            return None

    def _record_duplicate(self, account: Account, registering: bool) -> None:
        if registering:
            response = OperationResponse(OperationResponse.ALREADY_INITIATED)
        else:
            response = OperationResponse(
                OperationResponse.ALREADY_LOGGED, account.active_session
            )
        self._record_response(response)

    def call_register(self, login: str, password: str) -> OperationResponse:
        response = self.server_auth_data.register(login, password)
        return self._auth_response(
            login,
            response,
            (OperationResponse.ALREADY_INITIATED,),
            zero_session_allowed=False,
        )

    def call_login(self, login: str, password: str) -> OperationResponse:
        response = self.server_auth_data.login(login, password)
        return self._auth_response(
            login,
            response,
            (
                OperationResponse.NO_USER_INCORRECT_PASSWORD,
                OperationResponse.ALREADY_LOGGED,
            ),
            zero_session_allowed=True,
        )

    def _auth_response(
        self,
        login: str,
        response: OperationResponse,
        remote_codes: tuple[int, ...],
        *,
        zero_session_allowed: bool,
    ) -> OperationResponse:
        if response.code in (
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            *remote_codes,
        ):
            return response

        session = response.body
        if (
            response.code == OperationResponse.SUCCEED
            and type(session) is int
            and (zero_session_allowed or session != 0)
        ):
            account = Account(login)
            account.active_session = session
            account.init_data_storage(self.server_accounts_data)
            return OperationResponse(OperationResponse.SUCCEED, account)

        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def call_logout(self, account: Account) -> OperationResponse:
        session = account.get_active_session()
        if not session:
            return OperationResponse(OperationResponse.NOT_LOGGED)

        response = self.server_auth_data.logout(account.get_login(), session)
        if response.code in (
            OperationResponse.SUCCEED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.NOT_LOGGED,
            OperationResponse.INCORRECT_SESSION,
        ):
            return response
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def logout(self, account: Account | None) -> bool:
        if account is None or not account.get_login():
            self._record_response(OperationResponse(OperationResponse.NULL_ARGUMENT))
            return False

        with self.accounts_lock:
            login = account.get_login()
            active_account = self.active_accounts.get(login)
            if active_account is None:
                self._record_response(OperationResponse(OperationResponse.NOT_LOGGED))
                return False

            response = self.call_logout(active_account)
            if response.code == OperationResponse.SUCCEED:
                del self.active_accounts[login]
                return True

            self._record_response(response)
            return False

    def _record_response(self, response: OperationResponse) -> None:
        self.register_exception(OperationException(response))

    def register_exception(self, exception: OperationException) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return list(self.exceptions_list)
