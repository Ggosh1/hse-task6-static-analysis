import os
import shutil
import socket
import time
from pathlib import Path
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_port(process: Popen, host: str, port: int, timeout: float = 20.0) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited with code {process.returncode}")
        try:
            with socket.create_connection((host, port), timeout=0.3):
                return
        except OSError:
            time.sleep(0.1)
    raise RuntimeError(f"Server did not listen on {host}:{port} within {timeout}s")


def _stop(process: Popen) -> None:
    try:
        process.communicate("stop\n", timeout=5)
    except TimeoutExpired:
        process.terminate()
        try:
            process.wait(timeout=3)
        except TimeoutExpired:
            process.kill()
            process.wait()


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield
            return

        java = shutil.which("java")
        if java is None:
            pytest.fail("JDK 17 or newer is required for the Java integration tests")

        project_root = Path(__file__).resolve().parents[4]
        jar = project_root / "server" / "HomeTask04Java.jar"
        server_workdir = tmp_path_factory.mktemp("java-server")
        log_path = server_workdir / "server.log"

        with log_path.open("w") as log, Popen(
            [str(Path(java).resolve()), "-jar", str(jar)],
            cwd=server_workdir,
            stdin=PIPE,
            stdout=log,
            stderr=STDOUT,
            text=True,
        ) as process:
            try:
                _wait_port(process, "127.0.0.1", 7000)
                yield
            except RuntimeError as error:
                pytest.fail(f"{error}\n{log_path.read_text(errors='replace')}")
            finally:
                _stop(process)

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://127.0.0.1:7000"), None)

    def test_client_register_success(self):
        login = f"loginRegisterCorrect_{uuid4().hex}"
        account = self.client.register(login, "somePassword")
        assert account is not None
        assert account.active_session
        self.client.logout(account)

    def test_client_login_success(self):
        login = f"loginCorrectForRelogin_{uuid4().hex}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        account = self.client.login(login, "somePassword")
        assert account is not None
        assert account.active_session
        self.client.logout(account)
