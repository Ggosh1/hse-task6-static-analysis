# Статический анализ и тесты

## 1. Black

Команда `black --check --diff scripts/static_analysis.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff src/ru/__init__.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff src/ru/hse/Account.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff src/ru/hse/IAccountDataSource.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff src/ru/hse/IAuthorizationSource.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff src/ru/hse/OperationException.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff src/ru/hse/OperationResponse.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff src/ru/hse/__init__.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff src/ru/hse/client/AccountManager.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff src/ru/hse/client/ApiClient.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff src/ru/hse/client/Client.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff src/ru/hse/client/__init__.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff tests/ru/hse/client/TestServerClientSystem.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff tests/ru/hse/client/TestServerlessAccountManagerAuth.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff tests/ru/hse/client/TestServerlessAccountModuleData.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff tests/ru/hse/client/TestServerlessClientIntegrationAuth.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff tests/ru/hse/client/TestServerlessClientIntegrationData.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff tests/ru/hse/client/test_api_regressions.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

Команда `black --check --diff vulture_whitelist.py`  
Код завершения **0**

~~~~text
All done! ✨ 🍰 ✨
1 file would be left unchanged.
~~~~

## 2. Flake8

Команда `flake8 src --extend-ignore=CCR001`  
Код завершения **0**

~~~~text
(нет вывода)
~~~~

## 3. Cognitive complexity

Команда `flake8 src --select=CCR001 --max-cognitive-complexity=7`  
Код завершения **0**

~~~~text
(нет вывода)
~~~~

## 4. Pyrefly

Команда `pyrefly check --config pyrefly.toml`  
Код завершения **0**

~~~~text
 INFO Checking project configured at `./project/pyrefly.toml`
 INFO 0 errors
~~~~

## 5. Vulture

Команда `vulture src vulture_whitelist.py`  
Код завершения **0**

~~~~text
(нет вывода)
~~~~

## 6. Bandit

Команда `bandit -r src`  
Код завершения **0**

~~~~text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.10
[manager]	WARNING	Test in comment: fixed is not a test name or id, ignoring
[manager]	WARNING	Test in comment: binary is not a test name or id, ignoring
[manager]	WARNING	Test in comment: no is not a test name or id, ignoring
[manager]	WARNING	Test in comment: shell is not a test name or id, ignoring
[manager]	WARNING	Test in comment: or is not a test name or id, ignoring
[manager]	WARNING	Test in comment: host is not a test name or id, ignoring
[manager]	WARNING	Test in comment: options is not a test name or id, ignoring
Run started:2026-12-11 22:31:02.048333+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 550
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 2

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
~~~~

## 7. Pytest

Команда `pytest -q`  
Код завершения **1**

~~~~text
EE...................................................................... [ 91%]
.......                                                                  [100%]
==================================== ERRORS ====================================
____ ERROR at setup of TestServerClientSystem.test_client_register_success _____

tmp_path_factory = TempPathFactory(_given_basetemp=None, _trace=<pluggy._tracing.TagTracerSub object at 0x101f87fb0>, _basetemp=PosixPath.../folders/sc/lmvptp5j5yb77jyzgvy3ld1m0000gn/T/pytest-of-georgii/pytest-2'), _retention_count=3, _retention_policy='all')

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
>               url = _wait_server(process, log_path)

tests/ru/hse/client/TestServerClientSystem.py:69: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

process = <Popen: returncode: 1 args: ['<java-home>...>
log_path = PosixPath('<pytest-temp>')
timeout = 30.0

    def _wait_server(process: Popen, log_path: Path, timeout: float = 30.0) -> str:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if process.poll() is not None:
>               raise RuntimeError(f"Java server exited with code {process.returncode}")
E               RuntimeError: Java server exited with code 1

tests/ru/hse/client/TestServerClientSystem.py:19: RuntimeError

During handling of the above exception, another exception occurred:

tmp_path_factory = TempPathFactory(_given_basetemp=None, _trace=<pluggy._tracing.TagTracerSub object at 0x101f87fb0>, _basetemp=PosixPath.../folders/sc/lmvptp5j5yb77jyzgvy3ld1m0000gn/T/pytest-of-georgii/pytest-2'), _retention_count=3, _retention_policy='all')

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
>               pytest.fail(
                    f"{error}\n{log_path.read_text(encoding='utf-8', errors='replace')}"
                )
E               Failed: Java server exited with code 1
E               SLF4J(W): Class path contains multiple SLF4J providers.
E               SLF4J(W): Found provider [ch.qos.logback.classic.spi.LogbackServiceProvider@b1a58a3]
E               SLF4J(W): Found provider [org.slf4j.simple.SimpleServiceProvider@6438a396]
E               SLF4J(W): See https://www.slf4j.org/codes.html#multiple_bindings for an explanation.
E               SLF4J(I): Actual provider is of type [ch.qos.logback.classic.spi.LogbackServiceProvider@b1a58a3]
E               01:31:02.497 [main] INFO  com.zaxxer.hikari.HikariDataSource - HikariPool-1 - Starting...
E               01:31:02.658 [main] INFO  com.zaxxer.hikari.pool.PoolBase - HikariPool-1 - Driver does not support get/set network timeout for connections. (feature not supported)
E               01:31:02.659 [main] INFO  com.zaxxer.hikari.pool.HikariPool - HikariPool-1 - Added connection org.hsqldb.jdbc.JDBCConnection@53fdffa1
E               01:31:02.659 [main] INFO  com.zaxxer.hikari.HikariDataSource - HikariPool-1 - Start completed.
E               Тестовые данные добавлены.
E               01:31:02.735 [main] INFO  io.javalin.Javalin - Starting Javalin ...
E               01:31:02.736 [main] INFO  org.eclipse.jetty.server.Server - jetty-11.0.25; built: 2025-03-13T00:15:57.301Z; git: a2e9fae3ad8320f2a713d4fa29bba356a99d1295; jvm 21.0.8+9-b1038.73
E               01:31:02.745 [main] ERROR io.javalin.Javalin - Failed to start Javalin
E               01:31:02.745 [main] INFO  org.eclipse.jetty.server.Server - Stopped Server@1afdd473{STOPPING}[11.0.25,sto=0]
E               Exception in thread "main" io.javalin.util.JavalinBindException: Port already in use. Make sure no other process is using port 0 and try again.
E               	at io.javalin.jetty.JettyServer.start(JettyServer.kt:105)
E               	at io.javalin.Javalin.start(Javalin.java:123)
E               	at ru.hse.server.ApiServer.<init>(ApiServer.java:18)
E               	at ru.hse.server.Server.start(Server.java:16)
E               	at ru.hse.server.Server.main(Server.java:28)
E               Caused by: java.io.IOException: Failed to bind to 0.0.0.0/0.0.0.0:0
E               	at org.eclipse.jetty.server.ServerConnector.openAcceptChannel(ServerConnector.java:344)
E               	at org.eclipse.jetty.server.ServerConnector.open(ServerConnector.java:304)
E               	at org.eclipse.jetty.server.Server.lambda$doStart$0(Server.java:402)
E               	at java.base/java.util.stream.ForEachOps$ForEachOp$OfRef.accept(ForEachOps.java:184)
E               	at java.base/java.util.stream.ReferencePipeline$3$1.accept(ReferencePipeline.java:197)
E               	at java.base/java.util.stream.ReferencePipeline$2$1.accept(ReferencePipeline.java:179)
E               	at java.base/java.util.Spliterators$ArraySpliterator.forEachRemaining(Spliterators.java:1024)
E               	at java.base/java.util.stream.AbstractPipeline.copyInto(AbstractPipeline.java:509)
E               	at java.base/java.util.stream.AbstractPipeline.wrapAndCopyInto(AbstractPipeline.java:499)
E               	at java.base/java.util.stream.ForEachOps$ForEachOp.evaluateSequential(ForEachOps.java:151)
E               	at java.base/java.util.stream.ForEachOps$ForEachOp$OfRef.evaluateSequential(ForEachOps.java:174)
E               	at java.base/java.util.stream.AbstractPipeline.evaluate(AbstractPipeline.java:234)
E               	at java.base/java.util.stream.ReferencePipeline.forEach(ReferencePipeline.java:596)
E               	at org.eclipse.jetty.server.Server.doStart(Server.java:398)
E               	at org.eclipse.jetty.util.component.AbstractLifeCycle.start(AbstractLifeCycle.java:93)
E               	at io.javalin.jetty.JettyServer.start(JettyServer.kt:97)
E               	... 4 more
E               Caused by: java.net.SocketException: Operation not permitted
E               	at java.base/sun.nio.ch.Net.bind0(Native Method)
E               	at java.base/sun.nio.ch.Net.bind(Net.java:565)
E               	at java.base/sun.nio.ch.ServerSocketChannelImpl.netBind(ServerSocketChannelImpl.java:344)
E               	at java.base/sun.nio.ch.ServerSocketChannelImpl.bind(ServerSocketChannelImpl.java:301)
E               	at org.eclipse.jetty.server.ServerConnector.openAcceptChannel(ServerConnector.java:339)
E               	... 19 more

tests/ru/hse/client/TestServerClientSystem.py:72: Failed
______ ERROR at setup of TestServerClientSystem.test_client_login_success ______

tmp_path_factory = TempPathFactory(_given_basetemp=None, _trace=<pluggy._tracing.TagTracerSub object at 0x101f87fb0>, _basetemp=PosixPath.../folders/sc/lmvptp5j5yb77jyzgvy3ld1m0000gn/T/pytest-of-georgii/pytest-2'), _retention_count=3, _retention_policy='all')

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
>               url = _wait_server(process, log_path)

tests/ru/hse/client/TestServerClientSystem.py:69: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

process = <Popen: returncode: 1 args: ['<java-home>...>
log_path = PosixPath('<pytest-temp>')
timeout = 30.0

    def _wait_server(process: Popen, log_path: Path, timeout: float = 30.0) -> str:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if process.poll() is not None:
>               raise RuntimeError(f"Java server exited with code {process.returncode}")
E               RuntimeError: Java server exited with code 1

tests/ru/hse/client/TestServerClientSystem.py:19: RuntimeError

During handling of the above exception, another exception occurred:

tmp_path_factory = TempPathFactory(_given_basetemp=None, _trace=<pluggy._tracing.TagTracerSub object at 0x101f87fb0>, _basetemp=PosixPath.../folders/sc/lmvptp5j5yb77jyzgvy3ld1m0000gn/T/pytest-of-georgii/pytest-2'), _retention_count=3, _retention_policy='all')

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
>               pytest.fail(
                    f"{error}\n{log_path.read_text(encoding='utf-8', errors='replace')}"
                )
E               Failed: Java server exited with code 1
E               SLF4J(W): Class path contains multiple SLF4J providers.
E               SLF4J(W): Found provider [ch.qos.logback.classic.spi.LogbackServiceProvider@b1a58a3]
E               SLF4J(W): Found provider [org.slf4j.simple.SimpleServiceProvider@6438a396]
E               SLF4J(W): See https://www.slf4j.org/codes.html#multiple_bindings for an explanation.
E               SLF4J(I): Actual provider is of type [ch.qos.logback.classic.spi.LogbackServiceProvider@b1a58a3]
E               01:31:02.497 [main] INFO  com.zaxxer.hikari.HikariDataSource - HikariPool-1 - Starting...
E               01:31:02.658 [main] INFO  com.zaxxer.hikari.pool.PoolBase - HikariPool-1 - Driver does not support get/set network timeout for connections. (feature not supported)
E               01:31:02.659 [main] INFO  com.zaxxer.hikari.pool.HikariPool - HikariPool-1 - Added connection org.hsqldb.jdbc.JDBCConnection@53fdffa1
E               01:31:02.659 [main] INFO  com.zaxxer.hikari.HikariDataSource - HikariPool-1 - Start completed.
E               Тестовые данные добавлены.
E               01:31:02.735 [main] INFO  io.javalin.Javalin - Starting Javalin ...
E               01:31:02.736 [main] INFO  org.eclipse.jetty.server.Server - jetty-11.0.25; built: 2025-03-13T00:15:57.301Z; git: a2e9fae3ad8320f2a713d4fa29bba356a99d1295; jvm 21.0.8+9-b1038.73
E               01:31:02.745 [main] ERROR io.javalin.Javalin - Failed to start Javalin
E               01:31:02.745 [main] INFO  org.eclipse.jetty.server.Server - Stopped Server@1afdd473{STOPPING}[11.0.25,sto=0]
E               Exception in thread "main" io.javalin.util.JavalinBindException: Port already in use. Make sure no other process is using port 0 and try again.
E               	at io.javalin.jetty.JettyServer.start(JettyServer.kt:105)
E               	at io.javalin.Javalin.start(Javalin.java:123)
E               	at ru.hse.server.ApiServer.<init>(ApiServer.java:18)
E               	at ru.hse.server.Server.start(Server.java:16)
E               	at ru.hse.server.Server.main(Server.java:28)
E               Caused by: java.io.IOException: Failed to bind to 0.0.0.0/0.0.0.0:0
E               	at org.eclipse.jetty.server.ServerConnector.openAcceptChannel(ServerConnector.java:344)
E               	at org.eclipse.jetty.server.ServerConnector.open(ServerConnector.java:304)
E               	at org.eclipse.jetty.server.Server.lambda$doStart$0(Server.java:402)
E               	at java.base/java.util.stream.ForEachOps$ForEachOp$OfRef.accept(ForEachOps.java:184)
E               	at java.base/java.util.stream.ReferencePipeline$3$1.accept(ReferencePipeline.java:197)
E               	at java.base/java.util.stream.ReferencePipeline$2$1.accept(ReferencePipeline.java:179)
E               	at java.base/java.util.Spliterators$ArraySpliterator.forEachRemaining(Spliterators.java:1024)
E               	at java.base/java.util.stream.AbstractPipeline.copyInto(AbstractPipeline.java:509)
E               	at java.base/java.util.stream.AbstractPipeline.wrapAndCopyInto(AbstractPipeline.java:499)
E               	at java.base/java.util.stream.ForEachOps$ForEachOp.evaluateSequential(ForEachOps.java:151)
E               	at java.base/java.util.stream.ForEachOps$ForEachOp$OfRef.evaluateSequential(ForEachOps.java:174)
E               	at java.base/java.util.stream.AbstractPipeline.evaluate(AbstractPipeline.java:234)
E               	at java.base/java.util.stream.ReferencePipeline.forEach(ReferencePipeline.java:596)
E               	at org.eclipse.jetty.server.Server.doStart(Server.java:398)
E               	at org.eclipse.jetty.util.component.AbstractLifeCycle.start(AbstractLifeCycle.java:93)
E               	at io.javalin.jetty.JettyServer.start(JettyServer.kt:97)
E               	... 4 more
E               Caused by: java.net.SocketException: Operation not permitted
E               	at java.base/sun.nio.ch.Net.bind0(Native Method)
E               	at java.base/sun.nio.ch.Net.bind(Net.java:565)
E               	at java.base/sun.nio.ch.ServerSocketChannelImpl.netBind(ServerSocketChannelImpl.java:344)
E               	at java.base/sun.nio.ch.ServerSocketChannelImpl.bind(ServerSocketChannelImpl.java:301)
E               	at org.eclipse.jetty.server.ServerConnector.openAcceptChannel(ServerConnector.java:339)
E               	... 19 more

tests/ru/hse/client/TestServerClientSystem.py:72: Failed
=========================== short test summary info ============================
ERROR tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success
ERROR tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_login_success
77 passed, 2 errors in 5.78s
~~~~

Цепочка остановилась на первой неуспешной проверке.

## Дополнительные проверки локально

Команда `pytest -q --ignore=tests/ru/hse/client/TestServerClientSystem.py`  
Код завершения **0**, 77 тестов прошли.

### `vulture tests`

Код завершения **3**

~~~~text
tests/ru/hse/client/test_api_regressions.py:59: unused attribute 'text' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:111: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:266: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:329: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:603: unused attribute 'side_effect' (60% confidence)
~~~~

### `bandit -r tests`

Код завершения **1**

~~~~text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.10
Run started:2026-12-11 22:31:13.967417+00:00

Test results:
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: tests/ru/hse/client/TestServerClientSystem.py:7:0
6	from pathlib import Path
7	from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
8	from uuid import uuid4

--------------------------------------------------
>> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b603_subprocess_without_shell_equals_true.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:60:54
59	
60	    with log_path.open("w", encoding="utf-8") as log, Popen(
61	        [str(Path(java).resolve()), "-jar", str(jar), "0"],
62	        cwd=server_workdir,
63	        stdin=PIPE,
64	        stdout=log,
65	        stderr=STDOUT,
66	        text=True,
67	    ) as process:
68	        try:

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:90:8
89	        account = system_client.register(login, "somePassword")
90	        assert account is not None
91	        assert account.active_session is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:91:8
90	        assert account is not None
91	        assert account.active_session is not None
92	        assert system_client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:92:8
91	        assert account.active_session is not None
92	        assert system_client.logout(account)
93	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:97:8
96	        account = system_client.register(login, "somePassword")
97	        assert account is not None
98	        assert system_client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:98:8
97	        assert account is not None
98	        assert system_client.logout(account)
99	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:101:8
100	        account = system_client.login(login, "somePassword")
101	        assert account is not None
102	        assert account.active_session is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:102:8
101	        assert account is not None
102	        assert account.active_session is not None
103	        assert system_client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:103:8
102	        assert account.active_session is not None
103	        assert system_client.logout(account)

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:20:27
19	        correct_login = "user"
20	        correct_password = "somePassword"
21	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:35:8
34	        # assert
35	        assert account is not None, "Account is null after succeed login"
36	        assert account.active_session == correct_session, "Account session is incorrect"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:36:8
35	        assert account is not None, "Account is null after succeed login"
36	        assert account.active_session == correct_session, "Account session is incorrect"
37	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:37:8
36	        assert account.active_session == correct_session, "Account session is incorrect"
37	        assert (
38	            len(account_manager.get_exceptions()) == 0
39	        ), "Exceptions should be empty after successful login"
40	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:44:29
43	        correct_login = "user"
44	        incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
45	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:64:8
63	        # assert
64	        assert (
65	            account is None
66	        ), "Account is not null after login with invalid credentials"
67	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:67:8
66	        ), "Account is not null after login with invalid credentials"
67	        assert (
68	            len(exceptions) == 1
69	        ), "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
70	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:73:12
72	            response = exc.response
73	            assert (
74	                response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
75	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
76	            assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76:12
75	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
76	            assert (
77	                response.body is None
78	            ), "Response body is not null after incorrect credentials call of login"
79	        else:

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:87:29
86	        correct_login = "user"
87	        incorrect_password = "somePassword"
88	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:104:8
103	        # Asserts
104	        assert (
105	            account is None
106	        ), "Account не должен быть создан при уже существующей авторизации"
107	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:107:8
106	        ), "Account не должен быть создан при уже существующей авторизации"
107	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
108	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:108:8
107	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
108	        assert isinstance(
109	            exc, OperationException
110	        ), "Исключение должно быть типа OperationException"
111	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:111:8
110	        ), "Исключение должно быть типа OperationException"
111	        assert (
112	            exc.response.body == correct_session
113	        ), f"Session_id в ответе отличается от {correct_session}"
114	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:114:8
113	        ), f"Session_id в ответе отличается от {correct_session}"
114	        assert (
115	            exc.response.code == OperationResponse.ALREADY_LOGGED
116	        ), "Неверный код ошибки ALREADY_LOGGED"
117	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:121:29
120	        correct_login = "user"
121	        incorrect_password = "somePassword"
122	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:142:8
141	        # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
142	        assert (
143	            account is None
144	        ), "Account is not null after already logged state from local cache for login"
145	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:145:8
144	        ), "Account is not null after already logged state from local cache for login"
145	        assert (
146	            len(exceptions) == 1
147	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
148	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:148:8
147	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
148	        assert isinstance(
149	            exc, OperationException
150	        ), "Response is null after already logged state from local cache for login"
151	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:151:8
150	        ), "Response is null after already logged state from local cache for login"
151	        assert (
152	            exc.response.body == correct_session
153	        ), "Response body is equal to already logged session after already logged state from local cache for login"
154	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:154:8
153	        ), "Response body is equal to already logged session after already logged state from local cache for login"
154	        assert (
155	            exc.response.code == OperationResponse.ALREADY_LOGGED
156	        ), "Response code is not ALREADY LOGGED after already logged state from local cache for login"
157	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:162:27
161	        correct_login = "user"
162	        correct_password = "somePassword"
163	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:181:8
180	        # assert
181	        assert (
182	            logout_result is True
183	        ), "False returned after succeed call of logout on correct state and credentials"
184	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:184:8
183	        ), "False returned after succeed call of logout on correct state and credentials"
184	        assert (
185	            len(account_manager.get_exceptions()) == 0
186	        ), "Exceptions happens during succeed call of logout on correct state and credentials"
187	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:191:27
190	        correct_login = "user"
191	        correct_password = "somePassword"
192	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:211:8
210	        # assert
211	        assert (
212	            logout_result is False
213	        ), "Logout result is true for not_logged code from remote server during logout"
214	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:214:8
213	        ), "Logout result is true for not_logged code from remote server during logout"
214	        assert (
215	            len(account_manager.get_exceptions()) == 1
216	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
217	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:217:8
216	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
217	        assert (
218	            exc.response is not None
219	        ), "Response is null for not_logged code from remote server during logout"
220	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:220:8
219	        ), "Response is null for not_logged code from remote server during logout"
220	        assert (
221	            exc.response.body is None
222	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
223	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:223:8
222	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
223	        assert (
224	            exc.response.code == OperationResponse.NOT_LOGGED
225	        ), "Response code is not NOT LOGGED not_logged code from remote server during logout"
226	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:230:27
229	        correct_login = "user"
230	        correct_password = "somePassword"
231	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:251:8
250	        # assert
251	        assert (
252	            logout_result is False
253	        ), "Logout result is true for logout call with no account in cache"
254	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:254:8
253	        ), "Logout result is true for logout call with no account in cache"
254	        assert (
255	            len(account_manager.get_exceptions()) == 1
256	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
257	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:257:8
256	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
257	        assert (
258	            exc.response is not None
259	        ), "Response is null for logout call with no account in cache"
260	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:260:8
259	        ), "Response is null for logout call with no account in cache"
260	        assert (
261	            exc.response.body is None
262	        ), "Response body is not null for logout call with no account in cache"
263	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:263:8
262	        ), "Response body is not null for logout call with no account in cache"
263	        assert (
264	            exc.response.code == OperationResponse.NOT_LOGGED
265	        ), "Response code is not NOT LOGGED for logout call with no account in cache"
266	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:276:8
275	        exc = excinfo.value
276	        assert (
277	            exc is not None
278	        ), "Exception is null after account manager init with first null argument"
279	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:279:8
278	        ), "Exception is null after account manager init with first null argument"
279	        assert (
280	            exc.response is not None
281	        ), "Exception response is null after account manager init with first null argument"
282	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:282:8
281	        ), "Exception response is null after account manager init with first null argument"
282	        assert (
283	            exc.response.code == OperationResponse.NULL_ARGUMENT
284	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
285	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:285:8
284	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
285	        assert (
286	            exc.response.body is None
287	        ), "Exception response body is not null after account manager init with first null argument"
288	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:296:8
295	        exc = excinfo.value
296	        assert (
297	            exc is not None
298	        ), "Exception is null after account manager init with second null argument"
299	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:299:8
298	        ), "Exception is null after account manager init with second null argument"
299	        assert (
300	            exc.response is not None
301	        ), "Exception response is null after account manager init with second null argument"
302	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:302:8
301	        ), "Exception response is null after account manager init with second null argument"
302	        assert (
303	            exc.response.code == OperationResponse.NULL_ARGUMENT
304	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
305	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:305:8
304	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
305	        assert (
306	            exc.response.body is None
307	        ), "Exception response body is not null after account manager init with second null argument"
308	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:316:8
315	        exc = excinfo.value
316	        assert (
317	            exc is not None
318	        ), "Exception is null after account manager init with both null arguments"
319	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:319:8
318	        ), "Exception is null after account manager init with both null arguments"
319	        assert (
320	            exc.response is not None
321	        ), "Exception response is null after account manager init with both null arguments"
322	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:322:8
321	        ), "Exception response is null after account manager init with both null arguments"
322	        assert (
323	            exc.response.code == OperationResponse.NULL_ARGUMENT
324	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
325	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:325:8
324	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
325	        assert (
326	            exc.response.body is None
327	        ), "Exception response body is not null after account manager init with both null arguments"
328	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:342:8
341	        # Assert
342	        assert (
343	            account is None
344	        ), "Account is not null after login call with first null argument"
345	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:345:8
344	        ), "Account is not null after login call with first null argument"
345	        assert (
346	            len(exceptions) == 1
347	        ), "There are 0 or >1 exceptions after login call with first null argument"
348	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:348:8
347	        ), "There are 0 or >1 exceptions after login call with first null argument"
348	        assert (
349	            exc.response is not None
350	        ), "Exception response is null after login call with first null argument"
351	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:351:8
350	        ), "Exception response is null after login call with first null argument"
351	        assert (
352	            exc.response.code == OperationResponse.NULL_ARGUMENT
353	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
354	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:354:8
353	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
354	        assert (
355	            exc.response.body is None
356	        ), "Exception response body is not null after login call with first null argument"
357	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:368:8
367	        # assert
368	        assert (
369	            account is None
370	        ), "Account is not null after login call with second null argument"
371	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:371:8
370	        ), "Account is not null after login call with second null argument"
371	        assert (
372	            len(exceptions) == 1
373	        ), "There are 0 or >1 exceptions after login call with second null argument"
374	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:374:8
373	        ), "There are 0 or >1 exceptions after login call with second null argument"
374	        assert (
375	            exc.response is not None
376	        ), "Exception response is null after login call with second null argument"
377	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:377:8
376	        ), "Exception response is null after login call with second null argument"
377	        assert (
378	            exc.response.code == OperationResponse.NULL_ARGUMENT
379	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
380	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:380:8
379	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
380	        assert (
381	            exc.response.body is None
382	        ), "Exception response body is not null after login call with second null argument"
383	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:394:8
393	        # assert
394	        assert (
395	            not logout_result
396	        ), "Logout result is true after logout call with null argument"
397	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:397:8
396	        ), "Logout result is true after logout call with null argument"
397	        assert (
398	            len(exceptions) == 1
399	        ), "There are 0 or >1 exceptions after logout call with null argument"
400	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:400:8
399	        ), "There are 0 or >1 exceptions after logout call with null argument"
400	        assert (
401	            exc.response is not None
402	        ), "Exception response is null after logout call with null argument"
403	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:403:8
402	        ), "Exception response is null after logout call with null argument"
403	        assert (
404	            exc.response.code == OperationResponse.NULL_ARGUMENT
405	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
406	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:406:8
405	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
406	        assert (
407	            exc.response.body is None
408	        ), "Exception response body is not null after logout call with null argument"
409	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:413:27
412	        correct_login = "user"
413	        correct_password = "somePassword"
414	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:437:8
436	        # assert
437	        assert (
438	            not logout_result
439	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
440	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:440:8
439	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
440	        assert (
441	            len(exceptions) == 1
442	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
443	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:443:8
442	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
443	        assert (
444	            exc.response is not None
445	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
446	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:446:8
445	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
446	        assert (
447	            exc.response.code == OperationResponse.INCORRECT_SESSION
448	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
449	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:449:8
448	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
449	        assert (
450	            exc.response.body is None
451	        ), "Exception response body is not null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:27:8
26	        # assert
27	        assert (
28	            response is not None
29	        ), "Deposit function return is null for connection error"
30	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:30:8
29	        ), "Deposit function return is null for connection error"
30	        assert (
31	            response.code == OperationResponse.CONNECTION_ERROR
32	        ), "Error code incorrect during deposit"
33	        assert response.body is None, "Body should be null for connection error"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:33:8
32	        ), "Error code incorrect during deposit"
33	        assert response.body is None, "Body should be null for connection error"
34	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:57:8
56	        # assert
57	        assert response is not None, "Response is null for correct deposit"
58	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:58:8
57	        assert response is not None, "Response is null for correct deposit"
58	        assert (
59	            response.code == OperationResponse.SUCCEED
60	        ), "Response code is not succeed for correct deposit"
61	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:61:8
60	        ), "Response code is not succeed for correct deposit"
61	        assert (
62	            response.body is not None
63	        ), "Response data field is null for correct deposit"
64	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:64:8
63	        ), "Response data field is null for correct deposit"
64	        assert isinstance(
65	            response.body, float
66	        ), "Response data field value has incorrect type for correct deposit"
67	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:67:8
66	        ), "Response data field value has incorrect type for correct deposit"
67	        assert math.isclose(
68	            response.body, delta_correct, rel_tol=1e-3
69	        ), "Returned balance after correct deposit is not equal to value added by deposit"
70	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:99:8
98	        code_message = OperationResponse.code_to_error_message(exception_code)
99	        assert (
100	            response is not None
101	        ), f"Response is null on deposit with system code({code_message})"
102	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:102:8
101	        ), f"Response is null on deposit with system code({code_message})"
102	        assert (
103	            response.code == exception_code
104	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
105	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:105:8
104	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
105	        assert (
106	            response.body is None
107	        ), f"Reponse data field is not null for server code where it needs to be so({code_message})"
108	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:121:8
120	        # assert
121	        assert (
122	            response is not None
123	        ), "Response is not null for withdraw on not connected account"
124	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:124:8
123	        ), "Response is not null for withdraw on not connected account"
124	        assert (
125	            response.code == OperationResponse.CONNECTION_ERROR
126	        ), "Response code is not connection error for not connected account and withdraw call"
127	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:127:8
126	        ), "Response code is not connection error for not connected account and withdraw call"
127	        assert (
128	            response.body is None
129	        ), "Response code is not null for withdraw on not connected account"
130	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:152:8
151	        # Assert
152	        assert response is not None, "Response is null for too-much call on withdraw"
153	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:153:8
152	        assert response is not None, "Response is null for too-much call on withdraw"
153	        assert (
154	            response.code == OperationResponse.NO_MONEY
155	        ), "Response code is not NO_MONEY for too-much withdraw call"
156	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:156:8
155	        ), "Response code is not NO_MONEY for too-much withdraw call"
156	        assert math.isclose(
157	            response.body, init_balance, rel_tol=1e-3
158	        ), "Response data is not a start balance for NO_MONEY on too-much withdraw"
159	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:188:8
187	        # assert
188	        assert response is not None, "Response is null for correct withdraw"
189	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:189:8
188	        assert response is not None, "Response is null for correct withdraw"
189	        assert (
190	            response.code == OperationResponse.SUCCEED
191	        ), "Response code is not Succeed for correct withdraw"
192	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:192:8
191	        ), "Response code is not Succeed for correct withdraw"
192	        assert (
193	            response.body is not None
194	        ), "Response data is null when it needs to be not-null for correct withdraw"
195	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:195:8
194	        ), "Response data is null when it needs to be not-null for correct withdraw"
195	        assert isinstance(
196	            response.body, float
197	        ), "Response data type is not Double as expected for correct withdraw"
198	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:198:8
197	        ), "Response data type is not Double as expected for correct withdraw"
198	        assert math.isclose(
199	            response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3
200	        ), "Withdraw result is not equal to deposit-withdraw for correct withdraw"
201	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:229:8
228	        # assert
229	        assert (
230	            response is not None
231	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
232	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:232:8
231	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
232	        assert (
233	            response.code == exception_code
234	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
235	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:235:8
234	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
235	        assert (
236	            response.body is None
237	        ), f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
238	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:250:8
249	        # assert
250	        assert (
251	            response is not None
252	        ), "Response is null for getBalance on not connected account"
253	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:253:8
252	        ), "Response is null for getBalance on not connected account"
253	        assert (
254	            response.code == OperationResponse.CONNECTION_ERROR
255	        ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
256	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:256:8
255	        ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
256	        assert (
257	            response.body is None
258	        ), "Response data body should be None when no dataSource initialized"
259	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:279:8
278	
279	        assert response is not None, "Response is null for correct getBalance"
280	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:280:8
279	        assert response is not None, "Response is null for correct getBalance"
280	        assert (
281	            response.code == OperationResponse.SUCCEED
282	        ), "Response code is not succeed for correct getBalance"
283	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:283:8
282	        ), "Response code is not succeed for correct getBalance"
283	        assert (
284	            response.body is not None
285	        ), "Response data is null where it needs to be not null for correct getBalance"
286	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:286:8
285	        ), "Response data is null where it needs to be not null for correct getBalance"
286	        assert isinstance(
287	            response.body, float
288	        ), "Response data have incorrect type for correct getBalance"
289	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:289:8
288	        ), "Response data have incorrect type for correct getBalance"
289	        assert math.isclose(
290	            response.body, init_balance, rel_tol=1e-3
291	        ), "Response data is not equal to balance according to correct getBalance"
292	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:321:8
320	        # assert
321	        assert (
322	            response is not None
323	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
324	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:324:8
323	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
324	        assert (
325	            response.code == exception_code
326	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
327	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:327:8
326	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
327	        assert (
328	            response.body is None
329	        ), f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
330	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:339:8
338	        # assert
339	        assert (
340	            correct_login == account.get_login()
341	        ), "account login is not equal to passed throw constructor"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:21:27
20	        correct_login = "someLogin"
21	        correct_password = "somePassword"
22	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:36:8
35	        # assert
36	        assert account is not None, "Account is null after succeed login"
37	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:37:8
36	        assert account is not None, "Account is null after succeed login"
37	        assert (
38	            account.active_session == session_id
39	        ), "Active session incorrect after correct login"
40	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:52:27
51	        correct_login = "someLogin"
52	        correct_password = "somePassword"
53	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:70:8
69	        # assert
70	        assert (
71	            excinfo.value.response.code == exception_code
72	        ), "Exception code is not relevant to server answer"
73	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:77:27
76	        correct_login = "someLogin"
77	        correct_password = "somePassword"
78	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:100:8
99	        # assert
100	        assert (
101	            a is not None
102	        ), "Login - logout - login sequence needs to be succeed but it is not"
103	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:107:27
106	        correct_login = "someLogin"
107	        correct_password = "somePassword"
108	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:130:8
129	        exc = excinfo.value
130	        assert (
131	            exc.response.code == OperationResponse.ALREADY_LOGGED
132	        ), "Logout failed after succeed local login"
133	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:138:27
137	        correct_login = "someLogin"
138	        correct_password = "somePassword"
139	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:160:8
159	        # assert
160	        assert (
161	            exc is not None
162	        ), "server returned not logged logout is not resulted by non-empty exeption"
163	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:163:8
162	        ), "server returned not logged logout is not resulted by non-empty exeption"
163	        assert (
164	            exc.response is not None
165	        ), "server returned not logged logout causes null response"
166	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:166:8
165	        ), "server returned not logged logout causes null response"
166	        assert (
167	            exc.response.code == OperationResponse.NOT_LOGGED
168	        ), "server returned not logged logout causes non NOT LOGGER return code"
169	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:173:27
172	        correct_login = "someLogin"
173	        correct_password = "somePassword"
174	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:186:8
185	        exc = exc_info.value
186	        assert (
187	            exc is not None
188	        ), "not logged logout is not resulted by non-empty exeption"
189	        assert exc.response is not None, "not logged logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:189:8
188	        ), "not logged logout is not resulted by non-empty exeption"
189	        assert exc.response is not None, "not logged logout causes null response"
190	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:190:8
189	        assert exc.response is not None, "not logged logout causes null response"
190	        assert (
191	            exc.response.code == OperationResponse.NOT_LOGGED
192	        ), "not logged logout causes non NOT LOGGER return code"
193	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:197:27
196	        correct_login = "someLogin"
197	        correct_password = "somePassword"
198	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:216:8
215	        # assert
216	        assert result is True, "Logout not succeed but it tends to be so"
217	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:228:27
227	        correct_login = "someLogin"
228	        correct_password = "somePassword"
229	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:249:8
248	        exc = exc_info.value
249	        assert (
250	            exc.response is not None
251	        ), "Exception responce object is null after incorrect login"
252	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:252:8
251	        ), "Exception responce object is null after incorrect login"
252	        assert (
253	            exc.response.code == exception_code
254	        ), "Exception code is not relevant to server answer"
255	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:259:27
258	        correct_login = "someLogin"
259	        correct_password = "somePassword"
260	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:283:8
282	        # assert
283	        assert (
284	            exc is not None
285	        ), "second attempt logout is not resulted by non-empty exeption"
286	        assert exc.response is not None, "second attempt logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:286:8
285	        ), "second attempt logout is not resulted by non-empty exeption"
286	        assert exc.response is not None, "second attempt logout causes null response"
287	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:287:8
286	        assert exc.response is not None, "second attempt logout causes null response"
287	        assert (
288	            exc.response.code == OperationResponse.NOT_LOGGED
289	        ), "second attempt logout causes non NOT LOGGER return code"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:20:27
19	        correct_login = "someLogin"
20	        correct_password = "somePassword"
21	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:42:8
41	        # assert (сохраняем оригинальный текст)
42	        assert start_balance == ret_balance, "Start balance not equal to expected one"
43	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:47:27
46	        correct_login = "someLogin"
47	        correct_password = "somePassword"
48	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:77:8
76	        # assert (сохраняем оригинальный текст)
77	        assert (
78	            exc.response is not None
79	        ), "Exception responce is null during incorrect getBalance"
80	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:80:8
79	        ), "Exception responce is null during incorrect getBalance"
80	        assert (
81	            exc.response.code == OperationResponse.NOT_LOGGED
82	        ), "Exception code is not relevant to server answer during incorrect getBalance"
83	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:95:27
94	        correct_login = "someLogin"
95	        correct_password = "somePassword"
96	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:124:8
123	        )  # сохраняем оригинальное имя метода codeToErrorMessage как есть
124	        assert (
125	            exc.response is not None
126	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
127	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:127:8
126	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
127	        assert (
128	            exc.response.code == exception_code
129	        ), f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
130	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:134:27
133	        correct_login = "someLogin"
134	        correct_password = "somePassword"
135	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:154:8
153	        # assert
154	        assert (
155	            ret_balance == delta_correct_deposit
156	        ), "returned balance after correct deposit not equal to expected one"
157	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:161:27
160	        correct_login = "someLogin"
161	        correct_password = "somePassword"
162	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:185:8
184	        # assert
185	        assert (
186	            ret_balance == delta_correct_deposit
187	        ), "getBalance after correct deposit not equal to expected one"
188	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:192:27
191	        correct_login = "someLogin"
192	        correct_password = "somePassword"
193	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:223:8
222	        # assert
223	        assert (
224	            exc.response is not None
225	        ), "Exception responce is null for exception on incorrect deposit"
226	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:226:8
225	        ), "Exception responce is null for exception on incorrect deposit"
226	        assert (
227	            exc.response.code == OperationResponse.NOT_LOGGED
228	        ), "Exception code is not relevant to server answer for exception on incorrect deposit"
229	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:233:27
232	        correct_login = "someLogin"
233	        correct_password = "somePassword"
234	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:271:8
270	        # assert
271	        assert (
272	            start_balance == balance_after
273	        ), "After not logged deposit balance was changed"
274	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:286:27
285	        correct_login = "someLogin"
286	        correct_password = "somePassword"
287	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:308:8
307	        # assert
308	        assert (
309	            exception_code == exc.response.code
310	        ), "Exception code is not relevant to server answer"
311	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:323:27
322	        correct_login = "someLogin"
323	        correct_password = "somePassword"
324	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:355:8
354	        # assert
355	        assert (
356	            start_balance == balance_after_deposit
357	        ), "After unsucceed not logged deposit balance was changed"
358	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:362:27
361	        correct_login = "someLogin"
362	        correct_password = "somePassword"
363	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:385:8
384	        # assert
385	        assert (
386	            exception.response is not None
387	        ), "Response is null for no-money call of withdraw"
388	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:388:8
387	        ), "Response is null for no-money call of withdraw"
388	        assert (
389	            exception.response.code == OperationResponse.NO_MONEY
390	        ), "Return code is not NO MONEY for no-money call of withdraw"
391	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:391:8
390	        ), "Return code is not NO MONEY for no-money call of withdraw"
391	        assert (
392	            exception.response.body == initial_balance
393	        ), "Response body does not contain initial balance for no-money call of withdraw"
394	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:398:27
397	        correct_login = "someLogin"
398	        correct_password = "somePassword"
399	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:423:8
422	        # assert
423	        assert (
424	            actual_balance == deposit_amount - withdraw_amount
425	        ), "Incorrect balance after successful withdraw"
426	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:430:27
429	        correct_login = "someLogin"
430	        correct_password = "somePassword"
431	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:460:8
459	        # assert (сохранён оригинальный assert-текст)
460	        assert ret_balance == (
461	            delta_deposit - delta_withdraw
462	        ), "getBalance after correct withdraw not equal to expected one"
463	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:467:27
466	        correct_login = "someLogin"
467	        correct_password = "somePassword"
468	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:495:8
494	        # assert
495	        assert (
496	            exc.response is not None
497	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
498	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:498:8
497	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
498	        assert (
499	            exc.response.code == OperationResponse.NOT_LOGGED
500	        ), 'Exception code is not relevant to server answer after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
501	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:505:27
504	        correct_login = "someLogin"
505	        correct_password = "somePassword"
506	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:541:8
540	        # assert
541	        assert (
542	            balance_after == start_balance
543	        ), "After not logged withdraw balance was changed"
544	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:556:27
555	        correct_login = "someLogin"
556	        correct_password = "somePassword"
557	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:579:8
578	        # assert
579	        assert (
580	            exc.response is not None
581	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
582	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:582:8
581	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
582	        assert (
583	            exc.response.code == exception_code
584	        ), f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
585	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:597:27
596	        correct_login = "someLogin"
597	        correct_password = "somePassword"
598	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:629:8
628	        # assert
629	        assert (
630	            balance_after_withdraw == start_balance
631	        ), "After not logged withdraw the balance was changed"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:34:4
33	    result = OperationResponse.from_string(wire)
34	    assert result.code == OperationResponse.SUCCEED
35	    assert type(result.body) is type(value)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:35:4
34	    assert result.code == OperationResponse.SUCCEED
35	    assert type(result.body) is type(value)
36	    assert result.body == value

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:36:4
35	    assert type(result.body) is type(value)
36	    assert result.body == value
37	    assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:37:4
36	    assert result.body == value
37	    assert (
38	        OperationResponse(OperationResponse.SUCCEED, value).to_result_string() == wire
39	    )
40	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:46:4
45	    decoded = OperationResponse.from_string(result.to_result_string())
46	    assert decoded.code == OperationResponse.INCORRECT_RESPONSE
47	    assert str(decoded) == "INCORRECT RESPONCE[UNDEFINED ERROR[detail|more]]"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:47:4
46	    assert decoded.code == OperationResponse.INCORRECT_RESPONSE
47	    assert str(decoded) == "INCORRECT RESPONCE[UNDEFINED ERROR[detail|more]]"
48	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:52:4
51	    result = OperationResponse.from_string("0|2|bad base64")
52	    assert result.code == OperationResponse.UNDEFINED_ERROR
53	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:62:4
61	
62	    assert result.code == OperationResponse.SUCCEED
63	    assert post.call_args.args == (f"https://bank.example/account/{operation}",)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:63:4
62	    assert result.code == OperationResponse.SUCCEED
63	    assert post.call_args.args == (f"https://bank.example/account/{operation}",)
64	    assert post.call_args.kwargs["json"] == {

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:64:4
63	    assert post.call_args.args == (f"https://bank.example/account/{operation}",)
64	    assert post.call_args.kwargs["json"] == {
65	        "login": "name",
66	        "session": 10,
67	        "amount": 7.5,
68	    }
69	    assert all(value > 0 for value in post.call_args.kwargs["timeout"])

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:69:4
68	    }
69	    assert all(value > 0 for value in post.call_args.kwargs["timeout"])
70	    assert post.call_args.kwargs.get("verify", True) is True

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:70:4
69	    assert all(value > 0 for value in post.call_args.kwargs["timeout"])
70	    assert post.call_args.kwargs.get("verify", True) is True
71	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:79:4
78	        result = ApiClient("https://bank.example").get_balance("name", 10)
79	    assert result.code == OperationResponse.CONNECTION_ERROR
80	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:90:4
89	    account = client.register("demo", "sample")
90	    assert account is not None
91	    assert account.active_session == 0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:91:4
90	    assert account is not None
91	    assert account.active_session == 0
92	    assert client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/test_api_regressions.py:92:4
91	    assert account.active_session == 0
92	    assert client.logout(account)
93	    auth.logout.assert_called_once_with("demo", 0)

--------------------------------------------------

Code scanned:
	Total lines of code: 1399
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 197
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 33
		High: 164
Files skipped (0):
~~~~

