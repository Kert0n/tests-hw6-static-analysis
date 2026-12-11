"""Запуск проверок ДЗ6 и запись фактического отчёта."""

import argparse
import os
from pathlib import Path
import shlex
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def commands(baseline: bool) -> list[tuple[str, list[str]]]:
    whitelist = [] if baseline else ["vulture_whitelist.py"]
    test_config = [] if baseline else ["-c", "bandit-tests.yaml"]
    return [
        ("1. Black", ["black", "--check", "--diff", "src"]),
        ("2. Flake8", ["flake8", "--extend-ignore=CCR001", "src"]),
        (
            "3. Когнитивная сложность",
            ["flake8", "--select=CCR001", "--max-cognitive-complexity=7", "src"],
        ),
        (
            "4. Pyrefly",
            [
                "pyrefly",
                "check",
                "--config",
                "pyrefly.toml",
                "--python-interpreter-path",
                sys.executable,
                "--min-severity",
                "warn",
            ],
        ),
        ("5а. Vulture · src", ["vulture", "src", *whitelist]),
        ("5б. Vulture · src и tests", ["vulture", "src", "tests", *whitelist]),
        ("6а. Bandit · src", ["bandit", "-r", "src"]),
        ("6б. Bandit · tests", ["bandit", "-r", "tests", *test_config]),
        ("7. Pytest", [sys.executable, "-m", "pytest", "-q"]),
    ]


def run_checks(project: Path, report: Path, baseline: bool) -> int:
    report.parent.mkdir(parents=True, exist_ok=True)
    title = "Исходный проект" if baseline else "Проверка проекта"
    first_failure = 0
    env = os.environ.copy()
    # Добавляем каталог текущего Python в PATH, чтобы запускались анализаторы из этого же venv.
    env["PATH"] = os.pathsep.join(
        (str(Path(sys.executable).parent), env.get("PATH", os.defpath))
    )
    with report.open("w", encoding="utf-8") as out:
        print(f"# ДЗ6 · {title}", file=out)
        if commit := env.get("GITHUB_SHA"):
            print(f"\nКоммит `{commit}`.", file=out)
        for name, args in commands(baseline):
            command = shlex.join(args)
            print(f"\n{name}\n$ {command}", flush=True)
            try:
                result = subprocess.run(
                    args,
                    cwd=project,
                    env=env,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    errors="replace",
                )
                code, output = result.returncode, result.stdout
            except OSError as exc:
                code, output = 127, str(exc)
            print(output, end="" if output.endswith("\n") else "\n", flush=True)
            print(f"\n## {name}\n\n    $ {command}", file=out)
            for line in output.splitlines():
                print("    " + line, file=out)
            print(f"\nКод завершения: **{code}**.", file=out, flush=True)
            if code and not first_failure:
                first_failure = code if code > 0 else 128 - code
            if code and not baseline:
                print("\nЦепочка остановлена на этом шаге.", file=out)
                break
        status = "Обнаружены ошибки" if first_failure else "Все проверки пройдены"
        print(f"\n## Итог\n\n{status}.", file=out)
    return first_failure


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--baseline",
        type=Path,
        metavar="КАТАЛОГ",
        help="проверить исходный проект целиком, сохранив диагностику всех шагов",
    )
    parser.add_argument("--report", type=Path, help="путь для Markdown-отчёта")
    args = parser.parse_args()
    baseline = args.baseline is not None
    project = args.baseline.resolve() if baseline else ROOT
    if not (project / "pyrefly.toml").is_file() or not (project / "tests").is_dir():
        parser.error(f"не найдены pyrefly.toml или tests в {project}")
    filename = "baseline.md" if baseline else "factual.md"
    report = args.report or ROOT / "reports" / filename
    return run_checks(project, report, baseline)


if __name__ == "__main__":
    sys.exit(main())
