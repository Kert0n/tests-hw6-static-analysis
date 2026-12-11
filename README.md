# ДЗ6. Статический анализ и CI

Клиент управляет регистрацией, сессией и балансом счёта. В `server/` лежит Java-сервер из задания: `pytest` запускает его для системных тестов и останавливает после них.

## Запуск проверок

Нужны Python 3.12 и Java 17 или новее в `PATH`.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt -r requirements-analysis.txt
.venv/bin/python scripts/checks.py
```

Скрипт последовательно запускает Black, Flake8, отдельную проверку когнитивной сложности (`CCR001`), Pyrefly, Vulture (`src` и `src` + `tests`), Bandit (`src` и `tests`) и `pytest`. На первой ошибке цепочка останавливается и возвращает ненулевой код. Консольный вывод каждого шага записывается в `reports/factual.md`.

GitHub Actions выполняет ту же команду на `push` и `pull_request`, добавляет отчёт в Job Summary и загружает его как artifact `static-analysis-report`.

## Отчёты и исходная диагностика

- [Аналитический отчёт](reports/analysis.md) — разбор ошибок, выводы до и после исправлений, обоснование правок кода, настроек и исключений.
- [Вывод на исходном проекте](reports/baseline.md) и [вывод после исправления отступа `call_register`](reports/baseline-syntax.md).
- [Локальный прогон после исправлений](reports/local-evidence.md) — результаты полной цепочки и 75 тестов локально.
- Фактический отчёт CI (`reports/factual.md`) формируется автоматически в [GitHub Actions](https://github.com/Kert0n/tests-hw6-static-analysis/actions/workflows/static-analysis.yml) и приложен в архив сдачи.

Чтобы заново снять диагностику с распакованного исходного проекта из задания, запустите:

```bash
.venv/bin/python scripts/checks.py --baseline "/путь/к/Task 6"
```

С флагом `--baseline` скрипт прогоняет все шаги без остановки на первой ошибке, сохраняет вывод в `reports/baseline.md` и возвращает первый ненулевой код.
