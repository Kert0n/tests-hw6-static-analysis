# ДЗ6 · Локальная проверка после исправлений

Python 3.12.9, JDK 25. Домашние пути сокращены.

## 1. Black

    $ black --check --diff src
    All done! ✨ 🍰 ✨
    11 files would be left unchanged.

Код завершения: **0**.

## 2. Flake8

    $ flake8 --extend-ignore=CCR001 src

Код завершения: **0**.

## 3. Когнитивная сложность

    $ flake8 --select=CCR001 --max-cognitive-complexity=7 src

Код завершения: **0**.

## 4. Pyrefly

    $ pyrefly check --config pyrefly.toml --python-interpreter-path .venv/bin/python --min-severity warn
     INFO Checking project configured at `pyrefly.toml`
     INFO 0 errors

Код завершения: **0**.

## 5а. Vulture · src

    $ vulture src vulture_whitelist.py

Код завершения: **0**.

## 5б. Vulture · src и tests

    $ vulture src tests vulture_whitelist.py

Код завершения: **0**.

## 6а. Bandit · src

    $ bandit -r src
    [main]      INFO    profile include tests: None
    [main]      INFO    profile exclude tests: None
    [main]      INFO    cli include tests: None
    [main]      INFO    cli exclude tests: None
    [main]      INFO    running on Python 3.12.9
    Run started:2026-12-09 17:54:55.916610

    Test results:
        No issues identified.

    Code scanned:
        Total lines of code: 539
        Total lines skipped (#nosec): 0
        Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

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

Код завершения: **0**.

## 6б. Bandit · tests

    $ bandit -r tests -c bandit-tests.yaml
    [main]      INFO    profile include tests: None
    [main]      INFO    profile exclude tests: None
    [main]      INFO    cli include tests: None
    [main]      INFO    cli exclude tests: None
    [main]      INFO    using config: bandit-tests.yaml
    [main]      INFO    running on Python 3.12.9
    Run started:2026-12-09 17:54:56.005834

    Test results:
        No issues identified.

    Code scanned:
        Total lines of code: 937
        Total lines skipped (#nosec): 0
        Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 6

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

Код завершения: **0**.

## 7. Pytest

    $ .venv/bin/python -m pytest -q
    ........................................................................ [ 96%]
    ...                                                                      [100%]
    75 passed in 5.52s

Код завершения: **0**.

## Итог

Все проверки пройдены.
