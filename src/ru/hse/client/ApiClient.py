import os

# Only used by ping with a fixed system executable and no shell.
import subprocess  # nosec B404

import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str):
        self.connection_uri = url.rstrip("/")

    def _post(self, path: str, data: dict[str, str | int | float]) -> OperationResponse:
        try:
            response = requests.post(
                f"{self.connection_uri}{path}", json=data, timeout=(3.05, 10)
            )
            response.raise_for_status()
        except (requests.ConnectionError, requests.Timeout) as error:
            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(error))
        except requests.RequestException as error:
            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(error))

        return OperationResponse.from_string(response.text)

    def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/withdraw", {"login": login, "session": session, "amount": balance}
        )

    def deposit(self, login: str, session: int, amount: float) -> OperationResponse:
        return self._post(
            "/account/deposit", {"login": login, "session": session, "amount": amount}
        )

    def get_balance(self, login: str, session: int) -> OperationResponse:
        return self._post("/account/balance", {"login": login, "session": session})

    def register(self, login: str, password: str) -> OperationResponse:
        return self._post("/register", {"login": login, "password": password})

    def login(self, login: str, password: str) -> OperationResponse:
        return self._post("/login", {"login": login, "password": password})

    def logout(self, login: str, active_session: int) -> OperationResponse:
        return self._post(
            "/account/logout", {"login": login, "session": active_session}
        )

    def ping(self, host: str, retry_count: int) -> bool:
        if not host or host.startswith("-") or "\x00" in host:
            return False

        executable = next(
            (
                path
                for path in ("/usr/bin/ping", "/bin/ping", "/sbin/ping")
                if os.access(path, os.X_OK)
            ),
            None,
        )
        if executable is None:
            return False

        attempts = max(1, retry_count)
        try:
            result = (
                subprocess.run(  # nosec B603 - fixed binary, no shell or host options
                    [executable, "-c", str(attempts), host],
                    check=False,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    timeout=5 * attempts,
                )
            )
        except (OSError, subprocess.TimeoutExpired):
            return False
        return result.returncode == 0
