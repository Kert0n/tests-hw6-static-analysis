# ДЗ6. Статический анализ и CI

Клиент управляет регистрацией, сессией и балансом счёта. В `server/` лежит Java-сервер из задания. Pytest запускает его для системных тестов и останавливает после них.

## Проверка проекта

Нужны Python 3.12 и Java 17 или новее в `PATH`.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt -r requirements-analysis.txt
.venv/bin/python scripts/checks.py
```

Команда выполняет Black, Flake8, отдельную проверку когнитивной сложности, Pyrefly, Vulture, Bandit и pytest. В шаги Vulture и Bandit входит анализ тестов. При ошибке цепочка останавливается и возвращает код завершения проверки. Вывод каждого выполненного шага записывается в `reports/factual.md`.

GitHub Actions выполняет ту же команду при push и pull request, добавляет Markdown в сводку запуска и загружает его как artifact `static-analysis-report`.

## Исходный проект и отчёт

[Аналитический отчёт](reports/analysis.md) объясняет исправления и исключения. [Исходный вывод](reports/baseline.md) показывает, что нашли анализаторы на выданном коде. [Локальный прогон после исправлений](reports/local-evidence.md) содержит результаты всей цепочки и 75 тестов. Артефакт с консольным выводом CI доступен в сводке запуска. [GitHub Actions](https://github.com/Kert0n/tests-hw6-static-analysis/actions/workflows/static-analysis.yml)

Чтобы получить полный вывод до исправлений, передайте скрипту каталог с распакованным исходным проектом:

```bash
.venv/bin/python scripts/checks.py --baseline "/путь/к/Task 6"
```

Режим исходного прогона записывает диагностику всех шагов в `reports/baseline.md` и возвращает первый ненулевой код.
