# Аналитический отчёт по ДЗ6

В исходном проекте (`Task 6.zip`) метод `call_register` в `src/ru/hse/client/AccountManager.py` оказался без отступа на уровне модуля, а следующий метод `call_login` сохранил отступ класса. Из-за этого Python падал на строке 117 с `IndentationError`, а часть проверок останавливалась ещё на этапе разбора файла: Black завершался с кодом 123, Bandit пропускал `AccountManager.py`, Pyrefly сыпал каскадными ошибками отсутствующих методов, а `pytest` не мог собрать четыре из пяти тестовых файлов.

Чтобы увидеть все скрытые за синтаксической ошибкой замечания, исходная диагностика снята дважды:
- на нетронутом исходном проекте ([baseline.md](baseline.md), Python 3.12.9; `pytest` упал на сборке с кодом 2, до запуска Java-сервера не дошло);
- на копии исходного проекта, где исправлен только отступ `call_register` ([baseline-syntax.md](baseline-syntax.md), Python 3.12.9 и Java 25).

Полные логи после исправлений сохранены в [local-evidence.md](local-evidence.md) (локальный запуск) и в артефакте CI `static-analysis-report` (`reports/factual.md` в архиве сдачи; в git не коммитится, так как генерируется при каждом запуске [GitHub Actions](https://github.com/Kert0n/tests-hw6-static-analysis/actions/workflows/static-analysis.yml)).

---

## 1. Разбор ошибок и выводы до / после по шагам цепочки

### Шаг 1. Black (`black --check --diff src`)

- **До:** на исходном проекте 7 файлов требовали переформатирования, 3 соответствовали стилю, а `AccountManager.py` не распарсился (`exit 123`). После правки отступа `call_register` 8 файлов требовали переформатирования и 3 оставались без изменений (`exit 1`).
- **Что сделано:** все файлы `src/` отформатированы Black. Также отформатированы добавленные служебные файлы (`scripts/checks.py`, `vulture_whitelist.py`).
- **После:** `exit 0`, все 11 файлов `src/` без изменений.

```text
# До (baseline.md, код 123)
error: cannot format src/ru/hse/client/AccountManager.py: ... unindent does not match any outer indentation level (<unknown>, line 117)
7 files would be reformatted, 3 files would be left unchanged, 1 file would fail to reformat.

# До (baseline-syntax.md, код 1)
8 files would be reformatted, 3 files would be left unchanged.

# После (factual.md, код 0)
All done! ✨ 🍰 ✨
11 files would be left unchanged.
```

### Шаг 2. Flake8 (`flake8 --extend-ignore=CCR001 src`)

- **До:** на исходном проекте 56 замечаний (включая `E999 IndentationError` в `AccountManager.py:117`). После правки отступа открылись все 84 замечания:
  - 58 `E501` (строки длиннее стандартных 79 символов);
  - 11 `F401` (неиспользуемые импорты: `string` в `Account.py`; `Optional`, `Union`, `javaobj`, `JavaInt` в `OperationResponse.py`; `atexit`, `threading`, `collections`, `Dict` в `AccountManager.py`; `closing`, `urlencode` в `ApiClient.py`);
  - 7 `W292` (нет перевода строки в конце файла);
  - 2 `F821` (неопределённые имена: `random` в `Account.py:15` при генерации неиспользуемого `_private_key` и `timeout` в отладочной ветке `if timeout == -999` в `ApiClient.py:31`);
  - по одному `E203` (пробел перед `:` в срезе), `E225` (нет пробела перед `|`), `E303` (лишняя пустая строка), `E305` (недостаточно пустых строк после класса), `F811` (повторный `from threading import Lock`), `W293` (пробелы в пустой строке).
- **Что сделано:** удалены неиспользуемые импорты, дубль импорта `Lock`, мусорная генерация `_private_key` с `random` и сломанная ветка `if timeout == -999`. В `.flake8` задан `max-line-length = 88`, чтобы длина строки совпадала с Black.
- **После:** `exit 0`, вывод пустой.

```text
# До (baseline-syntax.md, код 1, фрагмент из 84 строк)
src/ru/hse/Account.py:1:1: F401 'string' imported but unused
src/ru/hse/Account.py:15:13: F821 undefined name 'random'
src/ru/hse/OperationResponse.py:69:82: E203 whitespace before ':'
src/ru/hse/client/AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3
src/ru/hse/client/ApiClient.py:31:16: F821 undefined name 'timeout'

# После (factual.md, код 0)
(пустой вывод)
```

### Шаг 3. Когнитивная сложность (`flake8 --select=CCR001 --max-cognitive-complexity=7 src`)

- **До:** 4 превышения порога 7 (`exit 1`):
  - `Account.withdraw`: **11**
  - `Account.deposit`: **8**
  - `Account.get_balance`: **9**
  - `OperationResponse.from_string`: **8**
- **Что сделано:**
  - В `Account` общая проверка кодов `CONNECTION_ERROR`, `NOT_LOGGED`, `UNDEFINED_ERROR` и числового тела (`isinstance(response.body, float)`) вынесена в статический метод `_balance_response(response, balance_codes)`. Специфика каждой операции (`INCORRECT_SESSION` и `NO_MONEY`) осталась в вызывающих методах, поэтому прежний контракт полностью сохранён.
  - В `OperationResponse.from_string` разбор заголовка (код ответа) отделён от декодирования тела, которое вынесено в `_decode_body(code, remainder)`.
- **После:** `exit 0`, все методы не превышают порог 7:
  - `Account.withdraw`: **3**, `Account.deposit`: **2**, `Account.get_balance`: **3**, `Account._balance_response`: **5**;
  - `OperationResponse.from_string`: **5**, `OperationResponse._decode_body`: **7**.

```text
# До (baseline-syntax.md, код 1)
src/ru/hse/Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src/ru/hse/Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src/ru/hse/Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src/ru/hse/OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)

# После (factual.md, код 0)
(пустой вывод)
```

### Шаг 4. Pyrefly (`pyrefly check --config pyrefly.toml --python-interpreter-path ... --min-severity warn`)

- **До:** на исходном проекте 38 ошибок и 1 предупреждение (`exit 1`). После правки отступа `call_register` осталось **17 ошибок и 1 предупреждение**:
  1. `Account.py:15` (`unknown-name`) — необъявленный `random`.
  2. `Account.py:17` (`unsupported-operation`) — запись `str` в `self._private_key = [None] * 256` (`list[None]`).
  3. `Account.py:60` (`WARN [unreachable]`) — недостижимый `return 42` после `return OperationResponse.NOT_LOGGED_RESPONSE`.
  4. `OperationResponse.py:103` (`not-callable`) — `return sb()` вызывал строку как функцию.
  5. `AccountManager.py:52, 80` (2× `bad-argument-type`) — `get_encoded_password` возвращал `Optional[str]`, а `call_register`/`call_login` принимали `str`.
  6. `AccountManager.py:65, 94` (2× `bad-argument-count`) — в `OperationException(...)` передавались 2 аргумента вместо одного `OperationResponse`.
  7. `AccountManager.py:142` (`bad-argument-type`) — `get_active_session()` не имел аннотации и мог вернуть `None`, а `IAuthorizationSource.logout` ожидал `int`.
  8. `AccountManager.py:174` (`missing-argument`, 2× `unexpected-keyword`) — в `logout` вызывался `OperationException(code=..., body=...)` вместо `OperationException(OperationResponse(...))`.
  9. `ApiClient.py:31, 33` (`unknown-name`, `bad-argument-type`) — необъявленный `timeout` и `time.sleep("5")` со строкой.
  10. `ApiClient.py:41` (`bad-override-param-name`) — параметр `amount` в `ApiClient.deposit` не совпадал с `balance` в `IAccountDataSource.deposit`.
  11. `Client.py:23, 40, 58` (3× `bad-index`) — `AccountManager.get_exceptions()` был аннотирован как `Collection[OperationException]`, у которого нет индексации и срезов `[size:]`.
- **Что сделано:** все 17 ошибок и 1 предупреждение исправлены напрямую в коде без `# type: ignore`, при исходном `pyrefly.toml`. Подробности по файлам — в разделе 2.
- **После:** `exit 0`, `INFO 0 errors` (и 0 предупреждений).

```text
# До (baseline-syntax.md, код 1, фрагмент из 17 ошибок + 1 warn)
 WARN This `return` statement is unreachable [unreachable] --> src/ru/hse/Account.py:60:13
ERROR Expected a callable, got `str` [not-callable] --> src/ru/hse/OperationResponse.py:103:20
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` ... [bad-argument-type]
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` ... [bad-override-param-name]
ERROR Cannot index into `Collection[OperationException]` [bad-index] --> src/ru/hse/client/Client.py:23:19
 INFO 17 errors

# После (factual.md, код 0)
 INFO Checking project configured at `.../pyrefly.toml`
 INFO 0 errors
```

### Шаг 5. Vulture (`src`, затем `src` и `tests`)

- **До (`vulture src`, `baseline-syntax.md`, код 3, 34 строки):**
  - *Реальный мёртвый код (удалён):* недостижимый `return 42` (`Account.py:60`), заведомо ложная ветвь `elif False: return 42` (`OperationResponse.py:70`), неиспользуемая `helper_function` с недостижимым `print` после `return` (`OperationResponse.py:114, 117`), неиспользуемый `ApiClient.ping_server` (`ApiClient.py:93`), 7 неиспользуемых импортов (`atexit`, `Dict`, `closing`, `urlencode`, `Union`, `javaobj`, `JavaInt`), неиспользуемый параметр `retry_count` в `ApiClient.ping` (теперь метод действительно делает `max(1, retry_count)` попыток).
  - *Публичный API / ложные срабатывания:* `Client.get_account_manager`, `IAuthorizationSource.ping` / `ApiClient.ping` и 8 предопределённых экземпляров `OperationResponse` (каждый давал по 2 строки: объявление в классе и присваивание ниже). Также на исходном коде `vulture src` помечал сам класс `Client` как неиспользуемый, поскольку его вызывают только тесты; после вынесения `Client._balance_result` класс ссылается сам на себя и дополнительно импортирован в `vulture_whitelist.py`.
- **До (`vulture src tests`, `baseline-syntax.md`, код 3, 150 строк: 33 из `src` + 117 из `tests`):** подробный разбор находок в тестах — в разделе 3.
- **После (`vulture src vulture_whitelist.py` и `vulture src tests vulture_whitelist.py`):** `exit 0`, вывод пустой.

```text
# До (baseline-syntax.md, код 3, фрагмент)
src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
tests/ru/hse/client/TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:26: unused attribute 'return_value' (60% confidence)

# После (factual.md, код 0 — оба прогона)
(пустой вывод)
```

### Шаг 6. Bandit (`bandit -r src` и `bandit -r tests -c bandit-tests.yaml`)

- **До в `src`:** на исходном проекте 12 замечаний и 1 пропущенный файл (`AccountManager.py`). После правки отступа — **16 замечаний** (`exit 1`):
  - 6× `B113` — вызовы `requests.post` без `timeout` в `ApiClient.py`;
  - 3× `B101` — `assert self.server_auth_data is not None` в `AccountManager.py`;
  - 2× `B602` — `subprocess.Popen(..., shell=True)` в `ApiClient.ping_server` и `ApiClient.ping`;
  - 1× `B501` — `verify=False` (отключена проверка TLS-сертификата) в `ApiClient.deposit`;
  - 1× `B311` — некриптографический `random` в `Account.__init__`;
  - 1× `B107` — пустая строка как значение по умолчанию `password: str = ""` в `AccountManager.get_encoded_password`;
  - 1× `B403` — `import pickle` в `OperationResponse.py`;
  - 1× `B404` — `import subprocess` в `ApiClient.py`.
- **До в `tests`:** **182 замечания** (`exit 1`) — 142× `B101`, 33× `B105`, 2× `B110`, 2× `B311`, по 1× `B404`, `B607`, `B603`. Разбор — в разделе 3.
- **После:** `exit 0`, `No issues identified` для `src` (3 точечных `# nosec`) и для `tests` (6 точечных `# nosec` + `B101` отключён для файлов тестов в `bandit-tests.yaml`).

```text
# До (baseline-syntax.md, bandit -r src, код 1, сводка)
Total issues (by severity): Low: 7, Medium: 6, High: 3
Files skipped (0)

# После (factual.md, bandit -r src, код 0)
Test results: No issues identified.
Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

# После (factual.md, bandit -r tests -c bandit-tests.yaml, код 0)
Test results: No issues identified.
Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 6
```

### Шаг 7. Pytest (`python -m pytest -q`)

- **До:** на исходном проекте `exit 2` (4 ошибки сборки тестов из-за `IndentationError` в `AccountManager.py:117`). После правки отступа — `60 failed, 11 passed` (`exit 1`): в частности, создание любого `Account` падало с `NameError: name 'random' is not defined`, а печать ответа с телом — с `TypeError: 'str' object is not callable`.
- **После:** `exit 0`, `75 passed` (71 исходный тест + 4 новых, включая 2 системных с Java-сервером).

```text
# До (baseline.md, код 2)
Interrupted: 4 errors during collection

# До (baseline-syntax.md, код 1)
60 failed, 11 passed in 5.69s

# После (factual.md, код 0)
........................................................................ [ 96%]
...                                                                      [100%]
75 passed
```

---

## 2. Обоснование изменений в `src/`

| Файл | Проблемы в исходнике | Что изменено и почему |
|---|---|---|
| `Account.py` | Неиспользуемый `import string`, неимпортированный `random` и неиспользуемый `self._private_key = [None] * 256` (F821, B311, Pyrefly `unsupported-operation`), недостижимый `return 42` в `deposit`, дублирование логики и CCR001 = 11 / 8 / 9. | Удалены `string`, `_private_key` и `return 42`. Добавлены аннотации типов (`storage`, `active_session`, сигнатуры методов). Общий разбор ответа вынесен в `_balance_response`, сохранив отдельные ветки `INCORRECT_SESSION` и `NO_MONEY` для каждой операции. |
| `AccountManager.py` | Сломанный отступ `call_register` (строка 117), 4 лишних импорта и дубль `Lock`, 3× `assert self.server_auth_data is not None` (B101), дефолт `password=""` (B107), некорректные вызовы `OperationException(...)` в `register`/`login`/`logout`, `get_exceptions() -> Collection[...]`, проверка сессии через `if answer:` / `if not account.get_active_session():`. | Восстановлен отступ `call_register`. Лишние импорты удалены. `assert` заменены на явную проверку `if self.server_auth_data is None: return OperationResponse.CONNECTION_ERROR_RESPONSE`. В `get_encoded_password` дефолт `""` заменён на `None` (при пустом или непереданном пароле метод по-прежнему возвращает `None`, но B107 пропадает). `register` и `login` передают в `call_*` уже проверенный `encoded: str`, а запись аккаунта/ошибки вынесена в `_remember_account` и `_account_response`. Проверки сессии переписаны на `isinstance(response.body, int)` и `session is None`, потому что выданный Java-сервер на чистой БД выдаёт первому пользователю `session = 0` (`bool(0) == False`). В `logout` ошибочные ветки делегированы `call_logout` (он всегда возвращает допустимый код или `INCORRECT_RESPONSE`), а работа с `self.active_accounts` обёрнута в `with self.accounts_lock:` для потокобезопасности наравне с `register` и `login`. Аннотация `get_exceptions()` уточнена с `Collection` до `list[OperationException]` (метод и раньше возвращал `list(self.exceptions_list)`). |
| `OperationException.py` | Не было аннотаций типов у `resp`, `to_result_string`, `__str__`. | Добавлены аннотации (`resp: OperationResponse`), чтобы Pyrefly знал тип `error.response`. |
| `OperationResponse.py` | 4 лишних импорта, предопределённые ответы инициализированы `None` в теле класса, CCR001 = 8 в `from_string`, мёртвые `elif False` и `helper_function` с `print` после `return`, баг `return sb()` в `__str__`. | Убраны лишние импорты и мёртвый код. Статическим экземплярам задан тип `ClassVar["OperationResponse"]`. В `from_string` декодирование тела вынесено в `_decode_body`, при ошибке формата возвращается `OperationResponse(UNDEFINED_ERROR, remainder)`. В `__str__` исправлен возврат строки (`return f"{message}[{self.body}]"` вместо `sb()`). Для `import pickle` оставлен точечный `# nosec B403` (см. раздел 4). |
| `ApiClient.py` | 2 лишних импорта, отладочная ветка `if timeout == -999: time.sleep("5")` в `withdraw`, 6 вызовов `requests.post` без `timeout` (B113), `verify=False` в `deposit` (B501), параметр `amount` вместо `balance` в `deposit`, 2× `Popen(..., shell=True)` (B602), неиспользуемый `ping_server` и неиспользуемый аргумент `retry_count` в `ping`. | Общая отправка вынесена в `_post(path, data)` с `timeout=10` и стандартной проверкой TLS (убран `verify=False`). `requests.ConnectionError` и `requests.Timeout` дают `CONNECTION_ERROR`, остальные `requests.RequestException` — `UNDEFINED_ERROR`. Параметр `deposit` переименован в `balance` по интерфейсу `IAccountDataSource` (ключ `"amount"` в JSON не менялся). Удалены `ping_server` и ветка с `timeout`. В `ping` хост валидируется регулярным выражением `r"[a-zA-Z0-9:][a-zA-Z0-9.:%_-]*"` (исключает флаги с `-` и спецсимволы), исполняемый файл находится через `shutil.which("ping")`, аргументы передаются списком в `subprocess.run(..., timeout=5)`, выполняются до `max(1, retry_count)` попыток. |
| `Client.py` | Отсутствовали аннотации типов; в `__init__` ветка `if isinstance(auth_source, str) and data_source is None:` пропускала в `else` пару `(str, IAccountDataSource)`, что нарушало типы при проверке Pyrefly; 3 метода авторизации и 3 метода баланса дублировали обработку ошибок. | В `__init__` проверка переписана как `if isinstance(auth_source, str):`: если при переданном URL второй аргумент `data_source` не `None`, выбрасывается `OperationException(OperationResponse.NULL_ARGUMENT)` (единственный код ошибки аргументов в протоколе). Это сужает тип `auth_source` в ветке `else` до `IAuthorizationSource \| None` для Pyrefly. Дублирование в `register`/`login`/`logout` и `get_balance`/`withdraw`/`deposit` вынесено в `_handle_errors` и `_balance_result` с сохранением исходного набора кодов исключений. |

---

## 3. Анализ `tests/` инструментами Vulture и Bandit

### Vulture в `tests/` (117 замечаний в `baseline-syntax.md`)

Vulture ищет мёртвый код статически по совпадению имён определений и чтений в AST, поэтому в тестах он смешивает реальный мусор с особенностями `pytest` и `unittest.mock`.

**Реальный мёртвый код и ошибка в тесте (исправлены):**
- 28 неиспользуемых переменных `encoded_password` и 3 `encodedIncorrect` — остатки порта тестов с Java, их значения никуда не передавались;
- 1 неиспользуемая переменная `manager = None` в `test_account_manager_init_null_argument_first`;
- Ошибка `a.activeSession = session_id` в `TestServerlessClientIntegrationAuth.py:148` — опечатка в camelCase создавала лишний динамический атрибут Python, тогда как `Account` читает `active_session`. Заменено на `a.active_session = session_id` и добавлена проверка `self.auth_source.logout.assert_not_called()`.
- Заодно удалены неиспользуемые переменные и импорты, которые Vulture не показал из-за совпадения имён в других функциях/файлах: `init_balance` (3 места в `TestServerlessAccountModuleData.py`), `start_balance` (2 места в `TestServerlessClientIntegrationData.py`), `data_source` и `delta_correct_deposit` (в `TestServerlessAccountManagerAuth.py`), а также неиспользуемые импорты `Account` (в `TestServerlessAccountManagerAuth.py`) и `AccountManager` (в `TestServerlessClientIntegrationAuth.py` и `TestServerlessClientIntegrationData.py`, оставшиеся после удаления `encoded_password`).

**Ложные срабатывания Vulture в `tests/`:**
- **78× `return_value` и 5× `side_effect`:** тесты только присваивают значения этим атрибутам моков, а читает их внутри себя `unittest.mock.Mock` при вызове. Удалять их нельзя — сломаются моки. Оба имени явно добавлены в `vulture_whitelist.py` (`Mock.return_value`, `Mock.side_effect`).
- **1× `server_for_tests` (`TestServerClientSystem.py:24`):** это `autouse=True` фикстура `pytest`, которую раннер вызывает автоматически без явного упоминания в сигнатурах тестов. При доработке системного теста фикстура переписана в две явные фикстуры `server_url` и `client(server_url)`, передаваемые в тесты параметрами — после этого Vulture перестал считать её неиспользуемой.

### Bandit в `tests/` (182 замечания в `baseline-syntax.md`)

- **142× `B101` (`assert_used`):** ложные срабатывания для тестов — в `pytest` оператор `assert` является основным способом проверки результата. Правило отключено точечно для шести файлов тестов в `bandit-tests.yaml`, а для `src/` оставлено включённым.
- **33× `B105` (`hardcoded_password_string`):** в тестах строка `"somePassword"` присваивалась переменным `correct_password` / `incorrect_password` 32 раза и `"wrongPassword"` 1 раз — это фиктивные тестовые данные для моков, не секреты. Чтобы не расставлять 33 директивы, `"somePassword"` вынесена в константу `SAMPLE_PASSWORD` в трёх файлах тестов (`# nosec B105`), ещё один `# nosec B105` стоит на `incorrect_password = "wrongPassword"`.
- **2× `B110` (`try_except_pass`):** два пустых `except Exception: pass` при остановке Java-процесса в `TestServerClientSystem.py`. Исправлены в `_stop_server`: используется `process.communicate("stop\n", timeout=5)` и явная обработка `TimeoutExpired` с эскалацией `terminate()` → `kill()`. Дополнительно в `TestServerlessClientIntegrationData.py` четыре блока `try: ... except OperationException: pass` заменены на `with suppress(OperationException):` ради читаемости (Bandit `B110` на них не срабатывал, так как исключение там было узким).
- **2× `B311` (`random`):** `randint(0, 2000)` для генерации логинов в системных тестах давал риск коллизии и предупреждение Bandit. Заменено на `uuid4().hex`.
- **1× `B404`, 1× `B607`, 1× `B603`:** запуск `HomeTask04Java.jar` через `Popen(["java", ...])`. `B607` (неполный путь к бинарнику) устранён поиском через `shutil.which("java")`. Для импорта `subprocess` и вызова `Popen` с аргументами списком оставлены точечные `# nosec B404` и `# nosec B603`.

### Прочие правки системных тестов и новые тесты

- **Изоляция и готовность Java-сервера (`TestServerClientSystem.py`):** вместо зашитого порта `7000` и общей базы в `server/` фикстура `server_url` выбирает свободный локальный порт и запускает JAR в отдельном временном каталоге (`tmp_path_factory`). В первом запуске CI ([run 48367916853](https://github.com/Kert0n/tests-hw6-static-analysis/actions/runs/48367916853)) системные тесты получили HTTP 404 на `/register`, потому что Javalin открывает TCP-порт раньше, чем регистрирует маршруты. Ожидание по TCP заменено на ожидание строки `Server is running on http://localhost:{port}` в логе сервера.
- **Проверка `session == 0`:** на чистой БД первый зарегистрированный пользователь получает `active_session = 0`. Прежний `assert account.active_session` падал на `0`, поэтому в системных тестах он заменён на `assert isinstance(account.active_session, int)`.
- **4 новых теста:** добавлены `test_register_and_logout_first_session` в `TestServerlessAccountManagerAuth.py` (проверяет регистрацию и выход для `session = 0`) и 3 теста в `TestApiClient.py` (проверка успешного `ApiClient.withdraw` с `timeout=10`, обработки `requests.Timeout` в `deposit` и разбора `OperationResponse.from_string` с разделителями `|` в текстовом теле).

---

## 4. Настройки инструментов, подавления и устройство CI

- **`.flake8`:** задан только `max-line-length = 88`, чтобы согласовать лимит длины строки с автоформаттером Black (по умолчанию у Flake8 — 79). Ни одно правило стиля в конфиге не отключено; `CCR001` исключается флагом `--extend-ignore=CCR001` на шаге 2 и проверяется отдельно с порогом 7 на шаге 3, как требует задание.
- **`pyrefly.toml` и `requirements-analysis.txt`:** `pyrefly.toml` сохранён без изменений из исходного архива, `requirements.txt` тоже не менялся (`pytest==8.1.1`, `javaobj-py3==0.4.4`, `requests==2.32.5`). Версии всех анализаторов закреплены в `requirements-analysis.txt`, туда же добавлен `types-requests`, чтобы Pyrefly проверял вызовы `requests`. При запуске передаются `--python-interpreter-path` (чтобы Pyrefly видел установленные пакеты из текущего venv) и `--min-severity warn` (чтобы предупреждения вроде `unreachable` не оставались незамеченными).
- **`vulture_whitelist.py`:** содержит только конкретные имена без массовых фильтров:
  - `Client.get_account_manager` — публичный метод доступа к `AccountManager` из исходного кода (помечен там для тестов, но текущими тестами не вызывается);
  - `ApiClient.ping` — публичный метод, реализующий `IAuthorizationSource.ping`;
  - `Mock.return_value`, `Mock.side_effect` — атрибуты `unittest.mock.Mock`, которым тесты присваивают значения;
  - 8 предопределённых экземпляров `OperationResponse` (`ACCOUNT_MANAGER_RESPONSE`, `NO_USER_INCORRECT_PASSWORD_RESPONSE`, `UNDEFINED_ERROR_RESPONSE`, `SUCCEED_RESPONSE`, `NO_MONEY_RESPONSE`, `ENCODING_ERROR_RESPONSE`, `ALREADY_INITIATED_RESPONSE`, `NULL_ARGUMENT_EXCEPTION`) — часть публичного API, повторяющая константы серверного JAR.
- **`bandit-tests.yaml`:** отключение (`skips`) правила `B101` (`assert_used`) ограничено шестью перечисленными файлами `tests/ru/hse/client/Test*.py`. Для `src/` правило `B101` активно, фильтрации по уровню серьёзности (`-l` / `-ll`) в CI нет.
- **Точечные директивы `# nosec` (3 в `src/`, 6 в `tests/`):**
  - `OperationResponse.py:2` (`# nosec B403` на `import pickle`): используется только сериализация `pickle.dumps` в `to_result_string()` для сохранения исходного формата протокола; десериализация `pickle.loads` не используется (входящие ответы в режиме `2` читает `javaobj`).
  - `ApiClient.py:3, 59` (`# nosec B404`, `# nosec B603`): вызов системного `ping` без `shell=True`, аргументы передаются списком, имя хоста предварительно проходит валидацию регулярным выражением, путь к бинарнику определяется через `shutil.which`.
  - `TestServerClientSystem.py:6, 59` (`# nosec B404`, `# nosec B603`): запуск выданного `HomeTask04Java.jar` без `shell=True`, аргументы — путь к Java из `shutil.which`, путь к локальному JAR и номер порта.
  - 4× `# nosec B105` в тестах: константа `SAMPLE_PASSWORD = "somePassword"` в трёх файлах тестов и `incorrect_password = "wrongPassword"` в `test_call_login_invalid_credentials`.
- **GitHub Actions (`.github/workflows/static-analysis.yml`) и `scripts/checks.py`:**
  - Workflow запускается на `push` и `pull_request`, ставит Python 3.12, Java 17 (Temurin) и зависимости из `requirements.txt` и `requirements-analysis.txt`. После предупреждения о выводе Node.js 20 из поддержки в первом запуске версии официальных Actions обновлены (`checkout@v5`, `setup-python@v6`, `setup-java@v5`, `upload-artifact@v6` на Node.js 24).
  - Все 6 проверок в заданном порядке + `pytest` выполняются последовательно через `python scripts/checks.py` без `|| true`, `--exit-zero` и `continue-on-error: true`. Вынос цепочки в один Python-скрипт вместо дублирования shell-команд в YAML гарантирует одинаковый запуск локально и в CI и аккуратную запись команды, stdout/stderr и кода возврата каждого шага в `reports/factual.md`. При первом ненулевом коде скрипт останавливает цепочку и завершается с этим кодом; последующие шаги публикации в `$GITHUB_STEP_SUMMARY` и загрузки артефакта `static-analysis-report` используют `if: always() && hashFiles(...)`, чтобы при падении отчёт тоже сохранялся, не меняя статус самого job на успешный.
  - `black --check --diff` проверяет каталог `src` (как и Flake8, CCR001, Pyrefly), чтобы не переписывать форматирование исходных тестов и сохранить чистый diff; собственные скрипты (`scripts/checks.py`, `vulture_whitelist.py`) также приведены к формату Black.

---

## 5. Итог после исправлений

- Все 6 шагов статического анализа (включая `Vulture` и `Bandit` по `tests/`) и `pytest` (75/75 тестов) проходят последовательно с кодом возврата `0` локально и в GitHub Actions.
- Повторный прогон ранних шагов (`Black`, `Flake8`, `CCR001`, `Pyrefly`) после правок поздних шагов не ломается.
- Полные отчёты: [baseline.md](baseline.md), [baseline-syntax.md](baseline-syntax.md), [local-evidence.md](local-evidence.md) и CI-артефакт `reports/factual.md` (приложен в архив сдачи и доступен в [GitHub Actions](https://github.com/Kert0n/tests-hw6-static-analysis/actions/workflows/static-analysis.yml)).
