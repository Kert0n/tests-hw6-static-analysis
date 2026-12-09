import os
import shutil
import socket
import time
from pathlib import Path
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired  # nosec B404
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_port(process: Popen, port: int, timeout: float = 12.0) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited with status {process.returncode}")
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.3):
                return
        except OSError:
            time.sleep(0.1)
    raise RuntimeError(f"Java server did not start on port {port} within {timeout}s")


def _stop_server(process: Popen) -> None:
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
def server_url(tmp_path_factory):
    external_url = os.getenv("SERVER_URL")
    if external_url:
        yield external_url
        return

    java = shutil.which("java")
    if java is None:
        pytest.fail("Java is required for the system tests")
    jar_path = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
    working_dir = tmp_path_factory.mktemp("hw6-java")
    log_path = working_dir / "server.log"
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]

    with log_path.open("w", encoding="utf-8") as log:
        # Запускаем установленную Java с выданным JAR и локальным портом.
        with Popen(  # nosec B603
            [java, "-jar", str(jar_path), str(port)],
            cwd=working_dir,
            stdin=PIPE,
            stdout=log,
            stderr=STDOUT,
            text=True,
        ) as process:
            try:
                _wait_port(process, port)
                yield f"http://127.0.0.1:{port}"
            except RuntimeError as error:
                pytest.fail(f"{error}\n{log_path.read_text(encoding='utf-8')}")
            finally:
                _stop_server(process)


@pytest.fixture
def client(server_url):
    return Client(server_url, None)


class TestServerClientSystem:
    def test_client_register_success(self, client):
        login = f"register_{uuid4().hex}"

        account = client.register(login, "somePassword")

        assert account is not None
        assert isinstance(account.active_session, int)

        client.logout(account)

    def test_client_login_success(self, client):
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        client.logout(account)

        account = client.login(login, "somePassword")

        assert account is not None
        assert isinstance(account.active_session, int)

        client.logout(account)
