import argparse
from pathlib import Path
import shlex
import subprocess
import sys


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run the seven Task 6 checks in order."
    )
    parser.add_argument("--output", type=Path, default=Path("static-analysis.md"))
    args = parser.parse_args()

    python_files = sorted(
        path
        for directory in ("src", "tests", "scripts")
        for path in Path(directory).rglob("*.py")
    )
    python_files.append(Path("vulture_whitelist.py"))
    checks = [
        ("Black", [["black", "--check", "--diff", str(path)] for path in python_files]),
        ("Flake8", [["flake8", "src", "--extend-ignore=CCR001"]]),
        (
            "Cognitive complexity",
            [["flake8", "src", "--select=CCR001", "--max-cognitive-complexity=7"]],
        ),
        ("Pyrefly", [["pyrefly", "check", "--config", "pyrefly.toml"]]),
        ("Vulture", [["vulture", "src", "vulture_whitelist.py"]]),
        ("Bandit", [["bandit", "-r", "src"]]),
        ("Pytest", [["pytest", "-q"]]),
    ]

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as report:
        report.write("# Статический анализ и тесты\n\n")
        for number, (name, commands) in enumerate(checks, 1):
            report.write(f"## {number}. {name}\n\n")
            step_code = 0
            for command in commands:
                cli = shlex.join(command)
                print(f"\n[{number}] {cli}", flush=True)
                result = subprocess.run(
                    command,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    encoding="utf-8",
                    errors="replace",
                    check=False,
                )
                print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
                output = result.stdout.rstrip() or "(нет вывода)"
                report.write(
                    f"Команда `{cli}`  \nКод завершения **{result.returncode}**\n\n"
                    f"~~~~text\n{output}\n~~~~\n\n"
                )
                if result.returncode and step_code == 0:
                    step_code = result.returncode
            report.flush()
            if step_code:
                report.write("Цепочка остановилась на первой неуспешной проверке.\n")
                return step_code

    return 0


if __name__ == "__main__":
    sys.exit(main())
