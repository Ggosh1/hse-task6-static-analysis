import os
import re
import shutil
import time
from collections.abc import Iterator
from pathlib import Path
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_server(process: Popen, log_path: Path, timeout: float = 30.0) -> str:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited with code {process.returncode}")

        output = log_path.read_text(encoding="utf-8", errors="replace")
        port = re.search(r"Listening on http://localhost:(\d+)\b", output)
        # Jetty can accept TCP connections before ApiServer registers its routes.
        if port and "Server is running on http://localhost:" in output:
            return f"http://127.0.0.1:{port[1]}"
        time.sleep(0.1)
    raise RuntimeError(
        f"Java server did not register its HTTP routes within {timeout}s"
    )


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


@pytest.fixture(scope="module")
def server_url(tmp_path_factory) -> Iterator[str]:
    external_url = os.getenv("SERVER_URL")
    if external_url:
        yield external_url
        return

    java = shutil.which("java")
    if java is None:
        pytest.fail("JDK 17 or newer is required for the Java integration tests")

    project_root = Path(__file__).resolve().parents[4]
    jar = project_root / "server" / "HomeTask04Java.jar"
    server_workdir = tmp_path_factory.mktemp("java-server")
    log_path = server_workdir / "server.log"

    with log_path.open("w", encoding="utf-8") as log, Popen(
        [str(Path(java).resolve()), "-jar", str(jar), "0"],
        cwd=server_workdir,
        stdin=PIPE,
        stdout=log,
        stderr=STDOUT,
        text=True,
    ) as process:
        try:
            url = _wait_server(process, log_path)
            yield url
        except RuntimeError as error:
            pytest.fail(
                f"{error}\n{log_path.read_text(encoding='utf-8', errors='replace')}"
            )
        finally:
            _stop(process)


@pytest.fixture
def system_client(server_url, monkeypatch) -> Client:
    if not os.getenv("SERVER_URL"):
        monkeypatch.setenv("no_proxy", "127.0.0.1,localhost")
    return Client(server_url, None)


class TestServerClientSystem:
    def test_client_register_success(self, system_client):
        login = f"reg_{uuid4().hex[:16]}"
        account = system_client.register(login, "somePassword")
        assert account is not None
        assert account.active_session is not None
        assert system_client.logout(account)

    def test_client_login_success(self, system_client):
        login = f"relogin_{uuid4().hex[:16]}"
        account = system_client.register(login, "somePassword")
        assert account is not None
        assert system_client.logout(account)

        account = system_client.login(login, "somePassword")
        assert account is not None
        assert account.active_session is not None
        assert system_client.logout(account)
