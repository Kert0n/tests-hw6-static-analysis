# ДЗ6 · Исходная выдача после исправления отступа `call_register`

Python 3.12.9, JDK 25. Домашние пути сокращены.

## 1. Black

    $ black --check --diff src
    --- src/ru/hse/OperationException.py        2026-12-09 17:41:24+00:00
    +++ src/ru/hse/OperationException.py        2026-12-09 17:54:56.752927+00:00
    @@ -4,6 +4,6 @@

         def to_result_string(self):
             return self.response.to_result_string()

         def __str__(self):
    -        return str(self.response)
    \ No newline at end of file
    +        return str(self.response)
    --- src/ru/hse/IAuthorizationSource.py      2026-12-09 17:41:24+00:00
    +++ src/ru/hse/IAuthorizationSource.py      2026-12-09 17:54:56.753298+00:00
    @@ -16,6 +16,6 @@
         def logout(self, login: str, active_session: int) -> OperationResponse:
             pass

         @abstractmethod
         def ping(self, host: str, retry_count: int) -> bool:
    -        pass
    \ No newline at end of file
    +        pass
    would reformat src/ru/hse/OperationException.py
    would reformat src/ru/hse/IAuthorizationSource.py
    --- src/ru/hse/IAccountDataSource.py        2026-12-09 17:41:24+00:00
    +++ src/ru/hse/IAccountDataSource.py        2026-12-09 17:54:56.754753+00:00
    @@ -12,6 +12,6 @@
         def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
             pass

         @abstractmethod
         def get_balance(self, login: str, session: int) -> OperationResponse:
    -        pass
    \ No newline at end of file
    +        pass
    would reformat src/ru/hse/IAccountDataSource.py
    --- src/ru/hse/Account.py   2026-12-09 17:41:24+00:00
    +++ src/ru/hse/Account.py   2026-12-09 17:54:56.768929+00:00
    @@ -86,6 +86,6 @@
                     return OperationResponse(OperationResponse.SUCCEED, response.body)

             return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

         def init_data_storage(self, accounts_data):
    -        self.storage = accounts_data
    \ No newline at end of file
    +        self.storage = accounts_data
    would reformat src/ru/hse/Account.py
    --- src/ru/hse/client/Client.py     2026-12-09 17:41:24+00:00
    +++ src/ru/hse/client/Client.py     2026-12-09 17:54:56.775024+00:00
    @@ -24,11 +24,11 @@
                 for oe in exs:
                     if oe.response.code in [
                         OperationResponse.NULL_ARGUMENT,
                         OperationResponse.ALREADY_INITIATED,
                         OperationResponse.UNDEFINED_ERROR,
    -                    OperationResponse.CONNECTION_ERROR
    +                    OperationResponse.CONNECTION_ERROR,
                     ]:
                         raise oe
                     else:
                         print(oe)
             return account
    @@ -42,11 +42,11 @@
                     if oe.response.code in [
                         OperationResponse.NULL_ARGUMENT,
                         OperationResponse.UNDEFINED_ERROR,
                         OperationResponse.CONNECTION_ERROR,
                         OperationResponse.ALREADY_LOGGED,
    -                    OperationResponse.NO_USER_INCORRECT_PASSWORD
    +                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
                     ]:
                         raise oe
                     else:
                         print(oe)
             return account
    @@ -60,11 +60,11 @@
                     if oe.response.code in [
                         OperationResponse.UNDEFINED_ERROR,
                         OperationResponse.NULL_ARGUMENT,
                         OperationResponse.NOT_LOGGED,
                         OperationResponse.INCORRECT_SESSION,
    -                    OperationResponse.CONNECTION_ERROR
    +                    OperationResponse.CONNECTION_ERROR,
                     ]:
                         raise oe
                     else:
                         print(oe)
             return result
    @@ -76,28 +76,28 @@
                 return response.body
             if response.code == OperationResponse.INCORRECT_RESPONSE:
                 print(response)
             else:
                 raise OperationException(response)
    -        return float('nan')
    +        return float("nan")

         @staticmethod
         def withdraw(account, amount):
             response = account.withdraw(amount)
             if response.code == OperationResponse.SUCCEED:
                 return response.body
             if response.code == OperationResponse.INCORRECT_RESPONSE:
                 print(response)
             else:
                 raise OperationException(response)
    -        return float('nan')
    +        return float("nan")

         @staticmethod
         def deposit(account, amount):
             response = account.deposit(amount)
             if response.code == OperationResponse.SUCCEED:
                 return response.body
             if response.code == OperationResponse.INCORRECT_RESPONSE:
                 print(response)
             else:
                 raise OperationException(response)
    -        return float('nan')
    \ No newline at end of file
    +        return float("nan")
    would reformat src/ru/hse/client/Client.py
    --- src/ru/hse/OperationResponse.py 2026-12-09 17:41:24+00:00
    +++ src/ru/hse/OperationResponse.py 2026-12-09 17:54:56.777096+00:00
    @@ -51,22 +51,24 @@
                 else:
                     sb += "|2|" + self._response_to_string(self.body)
             return sb

         @classmethod
    -    def from_string(cls, string: str) -> 'OperationResponse':
    +    def from_string(cls, string: str) -> "OperationResponse":
             ind = string.find("|")
             try:
                 if ind > -1:
                     code = int(string[:ind])
    -                string = string[ind+1:]
    +                string = string[ind + 1 :]
                     ind = string.find("|")
                     mode = int(string[:ind])
                     if mode == 1:
    -                    return OperationResponse(code, string[ind+1:])
    +                    return OperationResponse(code, string[ind + 1 :])
                     elif mode == 2:
    -                    return OperationResponse(code, cls._response_from_string(string[ind+1:]))
    +                    return OperationResponse(
    +                        code, cls._response_from_string(string[ind + 1 :])
    +                    )
                     elif mode == 3:
                         return OperationResponse(code, cls.from_string(string[ind + 1 :]))
                     elif False:
                         return 42

    @@ -90,11 +92,11 @@
                 cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
                 cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
                 cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
                 cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
                 cls.NULL_ARGUMENT: "Null argument is prohibited",
    -            cls.CONNECTION_ERROR: "No connection to server"
    +            cls.CONNECTION_ERROR: "No connection to server",
             }
             return messages.get(code, f"CODE_{code}")

         def __str__(self) -> str:
             sb = self.code_to_error_message(self.code)
    @@ -105,11 +107,11 @@

         @staticmethod
         def _response_to_string(obj: Any) -> str:
             try:
                 serialized = pickle.dumps(obj)
    -            return base64.b64encode(serialized).decode('utf-8')
    +            return base64.b64encode(serialized).decode("utf-8")
             except Exception as e:
                 raise RuntimeError(f"Serialization error: {e}")

         def helper_function():
             main_answer = 42
    @@ -124,17 +126,38 @@
                 java_obj = load(file_like)
                 return java_obj.value
             except Exception as e:
                 raise RuntimeError(f"Deserialization error: {e}")

    +
     # Инициализация статических экземпляров после определения класса
    -OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(OperationResponse.ALREADY_LOGGED, None)
    -OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(OperationResponse.NO_USER_INCORRECT_PASSWORD, None)
    -OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(OperationResponse.UNDEFINED_ERROR, None)
    -OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED, None)
    -OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
    +OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(
    +    OperationResponse.ALREADY_LOGGED, None
    +)
    +OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(
    +    OperationResponse.NO_USER_INCORRECT_PASSWORD, None
    +)
    +OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(
    +    OperationResponse.UNDEFINED_ERROR, None
    +)
    +OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(
    +    OperationResponse.NOT_LOGGED, None
    +)
    +OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    +    OperationResponse.INCORRECT_SESSION, None
    +)
     OperationResponse.SUCCEED_RESPONSE = OperationResponse(OperationResponse.SUCCEED, None)
    -OperationResponse.NO_MONEY_RESPONSE = OperationResponse(OperationResponse.NO_MONEY, None)
    -OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(OperationResponse.ENCODING_ERROR, None)
    -OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(OperationResponse.ALREADY_INITIATED, None)
    -OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(OperationResponse.NULL_ARGUMENT, None)
    -OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(OperationResponse.CONNECTION_ERROR, None)
    \ No newline at end of file
    +OperationResponse.NO_MONEY_RESPONSE = OperationResponse(
    +    OperationResponse.NO_MONEY, None
    +)
    +OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(
    +    OperationResponse.ENCODING_ERROR, None
    +)
    +OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(
    +    OperationResponse.ALREADY_INITIATED, None
    +)
    +OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(
    +    OperationResponse.NULL_ARGUMENT, None
    +)
    +OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    +    OperationResponse.CONNECTION_ERROR, None
    +)
    would reformat src/ru/hse/OperationResponse.py
    --- src/ru/hse/client/ApiClient.py  2026-12-09 17:41:24+00:00
    +++ src/ru/hse/client/ApiClient.py  2026-12-09 17:54:56.779398+00:00
    @@ -7,46 +7,38 @@
     from ru.hse.IAccountDataSource import IAccountDataSource
     from ru.hse.IAuthorizationSource import IAuthorizationSource
     from ru.hse.OperationResponse import OperationResponse


    -class ApiClient (IAccountDataSource, IAuthorizationSource):
    +class ApiClient(IAccountDataSource, IAuthorizationSource):
         def __init__(self, url):
             self.connection_uri = url

         def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
             # Формируем JSON-тело запроса (используем словарь для гарантии корректности)
    -        json_body = {
    -            "login": login,
    -            "session": session,
    -            "amount": balance
    -        }
    -        headers = {'Content-Type': 'application/json'}
    +        json_body = {"login": login, "session": session, "amount": balance}
    +        headers = {"Content-Type": "application/json"}
             try:
                 response = requests.post(
                     f"{self.connection_uri}/account/withdraw",
                     json=json_body,
    -                headers=headers
    +                headers=headers,
                 )
                 response.raise_for_status()
                 if timeout == -999:
                     import time
    +
                     time.sleep("5")
                 return OperationResponse.from_string(response.text)
             except requests.ConnectionError as ce:
                 return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
             except Exception as e:
                 return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))

    -
         def deposit(self, login, session, amount):
    -        json_body = {
    -            "login": login,
    -            "session": session,
    -            "amount": amount
    -        }
    -        headers = {'Content-Type': 'application/json'}
    +        json_body = {"login": login, "session": session, "amount": amount}
    +        headers = {"Content-Type": "application/json"}
             try:
                 response = requests.post(
                     f"{self.connection_uri}/account/deposit",
                     json=json_body,
                     headers=headers,
    @@ -58,79 +50,71 @@
                 return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
             except Exception as e:
                 return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))

         def get_balance(self, login, session):
    -        json_body = {
    -            "login": login,
    -            "session": session
    -        }
    -        headers = {'Content-Type': 'application/json'}
    +        json_body = {"login": login, "session": session}
    +        headers = {"Content-Type": "application/json"}
             try:
    -            response = requests.post(f"{self.connection_uri}/account/balance", json=json_body, headers=headers)
    +            response = requests.post(
    +                f"{self.connection_uri}/account/balance",
    +                json=json_body,
    +                headers=headers,
    +            )
                 response.raise_for_status()
                 return OperationResponse.from_string(response.text)
             except requests.ConnectionError as ce:
                 return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
             except Exception as e:
                 return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))

         def register(self, login: str, password: str) -> OperationResponse:
             data = {"login": login, "password": password}
    -        headers = {'Content-Type': 'application/json'}
    +        headers = {"Content-Type": "application/json"}
             try:
                 response = requests.post(
    -                f"{self.connection_uri}/register",
    -                json=data,
    -                headers=headers
    +                f"{self.connection_uri}/register", json=data, headers=headers
                 )
                 response.raise_for_status()
                 return OperationResponse.from_string(response.text)
             except requests.ConnectionError as ce:
                 return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
             except Exception as e:
                 return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))

         def ping_server(self, host: str):
             return subprocess.Popen(f"ping -1 {host}", shell=True)
    -
    +
         def ping(self, host: str, retry_count: int) -> bool:
             proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
             return proc.wait() == 0

         def login(self, login: str, password: str) -> OperationResponse:
             data = {"login": login, "password": password}
    -        headers = {'Content-Type': 'application/json'}
    +        headers = {"Content-Type": "application/json"}

             try:
                 response = requests.post(
    -                f"{self.connection_uri}/login",
    -                json=data,
    -                headers=headers
    +                f"{self.connection_uri}/login", json=data, headers=headers
                 )

                 response.raise_for_status()
                 return OperationResponse.from_string(response.text)
             except requests.ConnectionError as ce:
                 return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
             except Exception as e:
                 return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))

         def logout(self, login, active_session):
    -        json_body = {
    -            "login": login,
    -            "session": active_session
    -        }
    -        headers = {'Content-Type': 'application/json'}
    +        json_body = {"login": login, "session": active_session}
    +        headers = {"Content-Type": "application/json"}
             try:
                 response = requests.post(
    -                f"{self.connection_uri}/account/logout",
    -                json=json_body,
    -                headers=headers
    +                f"{self.connection_uri}/account/logout", json=json_body, headers=headers
                 )

                 response.raise_for_status()
                 return OperationResponse.from_string(response.text)
             except requests.ConnectionError as ce:
                 return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
             except Exception as e:
    -            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
    \ No newline at end of file
    +            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
    would reformat src/ru/hse/client/ApiClient.py
    --- src/ru/hse/client/AccountManager.py     2026-12-09 17:52:01.856305+00:00
    +++ src/ru/hse/client/AccountManager.py     2026-12-09 17:54:56.803810+00:00
    @@ -14,11 +14,13 @@
     from threading import Lock
     from typing import Collection, Optional


     class AccountManager:
    -    def __init__(self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource):
    +    def __init__(
    +        self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource
    +    ):
             self.server_auth_data: Optional[IAuthorizationSource] = None
             self.server_accounts_data: Optional[IAccountDataSource] = None
             self.exceptions_list = deque()
             self.accounts_lock = Lock()
             self.exceptions_lock = Lock()
    @@ -29,71 +31,106 @@
         def get_encoded_password(password: str = "") -> Optional[str]:
             return f"encoded_{password}" if password else None

         def init(self, auth_source: IAuthorizationSource, data_source: IAccountDataSource):
             if self.server_auth_data or self.server_accounts_data:
    -            raise OperationException(OperationResponse(code=OperationResponse.ALREADY_INITIATED))
    +            raise OperationException(
    +                OperationResponse(code=OperationResponse.ALREADY_INITIATED)
    +            )
             if not auth_source or not data_source:
    -            raise OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT))
    +            raise OperationException(
    +                OperationResponse(code=OperationResponse.NULL_ARGUMENT)
    +            )
             self.server_auth_data = auth_source
             self.server_accounts_data = data_source

         def register(self, login: str, password: str) -> Optional[Account]:
             if not login or not password:
    -            self.register_exception(OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT)))
    +            self.register_exception(
    +                OperationException(
    +                    OperationResponse(code=OperationResponse.NULL_ARGUMENT)
    +                )
    +            )
                 return None

             with self.accounts_lock:
                 active_account = self.active_accounts.get(login)
                 if active_account:
    -                self.register_exception(OperationException(OperationResponse(code=OperationResponse.ALREADY_INITIATED)))
    +                self.register_exception(
    +                    OperationException(
    +                        OperationResponse(code=OperationResponse.ALREADY_INITIATED)
    +                    )
    +                )
                     return None

                 hashed = self.get_encoded_password(password)
                 response = self.call_register(login, hashed)
                 if response.code == OperationResponse.SUCCEED:
                     account = response.body
                     self.active_accounts[login] = account
                     return account
                 else:
                     match response.code:
    -                    case OperationResponse.CONNECTION_ERROR | \
    -                         OperationResponse.UNDEFINED_ERROR | \
    -                         OperationResponse.INCORRECT_RESPONSE | \
    -                         OperationResponse.ALREADY_LOGGED:
    +                    case (
    +                        OperationResponse.CONNECTION_ERROR
    +                        | OperationResponse.UNDEFINED_ERROR
    +                        | OperationResponse.INCORRECT_RESPONSE
    +                        | OperationResponse.ALREADY_LOGGED
    +                    ):
                             self.register_exception(OperationException(response))
                         case _:
    -                        self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
    +                        self.register_exception(
    +                            OperationException(
    +                                OperationResponse.INCORRECT_RESPONSE, response
    +                            )
    +                        )
                 return None

         def login(self, login: str, password: str) -> Optional[Account]:
             if not login or not password:
    -            self.register_exception(OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT)))
    +            self.register_exception(
    +                OperationException(
    +                    OperationResponse(code=OperationResponse.NULL_ARGUMENT)
    +                )
    +            )
                 return None

             with self.accounts_lock:
                 active_account = self.active_accounts.get(login)
                 if active_account:
    -                self.register_exception(OperationException(OperationResponse(code=OperationResponse.ALREADY_LOGGED, body=active_account.active_session)))
    +                self.register_exception(
    +                    OperationException(
    +                        OperationResponse(
    +                            code=OperationResponse.ALREADY_LOGGED,
    +                            body=active_account.active_session,
    +                        )
    +                    )
    +                )
                     return None

                 hashed = self.get_encoded_password(password)
                 response = self.call_login(login, hashed)
                 if response.code == OperationResponse.SUCCEED:
                     account = response.body
                     self.active_accounts[login] = account
                     return account
                 else:
                     match response.code:
    -                    case OperationResponse.CONNECTION_ERROR | \
    -                         OperationResponse.UNDEFINED_ERROR| \
    -                         OperationResponse.NO_USER_INCORRECT_PASSWORD | \
    -                         OperationResponse.INCORRECT_RESPONSE | \
    -                         OperationResponse.ALREADY_LOGGED:
    +                    case (
    +                        OperationResponse.CONNECTION_ERROR
    +                        | OperationResponse.UNDEFINED_ERROR
    +                        | OperationResponse.NO_USER_INCORRECT_PASSWORD
    +                        | OperationResponse.INCORRECT_RESPONSE
    +                        | OperationResponse.ALREADY_LOGGED
    +                    ):
                             self.register_exception(OperationException(response))
                         case _:
    -                        self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
    +                        self.register_exception(
    +                            OperationException(
    +                                OperationResponse.INCORRECT_RESPONSE, response
    +                            )
    +                        )
                 return None

         def call_register(self, login: str, password: str) -> OperationResponse:
             assert self.server_auth_data is not None
             response = self.server_auth_data.register(login, password)
    @@ -104,17 +141,23 @@
                     account.active_session = answer
                     account.init_data_storage(self.server_accounts_data)
                     return OperationResponse(code=OperationResponse.SUCCEED, body=account)
             else:
                 match response.code:
    -                case OperationResponse.CONNECTION_ERROR | \
    -                     OperationResponse.UNDEFINED_ERROR | \
    -                     OperationResponse.ALREADY_INITIATED:
    +                case (
    +                    OperationResponse.CONNECTION_ERROR
    +                    | OperationResponse.UNDEFINED_ERROR
    +                    | OperationResponse.ALREADY_INITIATED
    +                ):
                         return response
                     case _:
    -                    return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
    -        return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
    +                    return OperationResponse(
    +                        code=OperationResponse.INCORRECT_RESPONSE, body=response
    +                    )
    +        return OperationResponse(
    +            code=OperationResponse.INCORRECT_RESPONSE, body=response
    +        )

         def call_login(self, login: str, password: str) -> OperationResponse:
             assert self.server_auth_data is not None
             response = self.server_auth_data.login(login, password)
             if response.code == OperationResponse.SUCCEED:
    @@ -124,56 +167,80 @@
                     account.active_session = answer
                     account.init_data_storage(self.server_accounts_data)
                     return OperationResponse(code=OperationResponse.SUCCEED, body=account)
             else:
                 match response.code:
    -                case OperationResponse.CONNECTION_ERROR | \
    -                     OperationResponse.UNDEFINED_ERROR | \
    -                     OperationResponse.NO_USER_INCORRECT_PASSWORD | \
    -                     OperationResponse.ALREADY_LOGGED:
    +                case (
    +                    OperationResponse.CONNECTION_ERROR
    +                    | OperationResponse.UNDEFINED_ERROR
    +                    | OperationResponse.NO_USER_INCORRECT_PASSWORD
    +                    | OperationResponse.ALREADY_LOGGED
    +                ):
                         return response
                     case _:
    -                    return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
    -        return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
    +                    return OperationResponse(
    +                        code=OperationResponse.INCORRECT_RESPONSE, body=response
    +                    )
    +        return OperationResponse(
    +            code=OperationResponse.INCORRECT_RESPONSE, body=response
    +        )

         def call_logout(self, account: Account) -> OperationResponse:
             assert self.server_auth_data is not None
             if not account.get_active_session():
                 return OperationResponse(code=OperationResponse.NOT_LOGGED)
    -        response = self.server_auth_data.logout(account.get_login(), account.get_active_session())
    +        response = self.server_auth_data.logout(
    +            account.get_login(), account.get_active_session()
    +        )
             match response.code:
    -            case OperationResponse.SUCCEED | \
    -                 OperationResponse.CONNECTION_ERROR | \
    -                 OperationResponse.UNDEFINED_ERROR | \
    -                 OperationResponse.NOT_LOGGED | \
    -                 OperationResponse.INCORRECT_SESSION:
    +            case (
    +                OperationResponse.SUCCEED
    +                | OperationResponse.CONNECTION_ERROR
    +                | OperationResponse.UNDEFINED_ERROR
    +                | OperationResponse.NOT_LOGGED
    +                | OperationResponse.INCORRECT_SESSION
    +            ):
                     return response
                 case _:
    -                return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
    +                return OperationResponse(
    +                    code=OperationResponse.INCORRECT_RESPONSE, body=response
    +                )

         def logout(self, account: Account) -> bool:
             if not account or not account.get_login():
    -            self.register_exception(OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT)))
    +            self.register_exception(
    +                OperationException(
    +                    OperationResponse(code=OperationResponse.NULL_ARGUMENT)
    +                )
    +            )
                 return False
             active_account = self.active_accounts.get(account.get_login())
             if not active_account:
    -            self.register_exception(OperationException(OperationResponse(code=OperationResponse.NOT_LOGGED)))
    +            self.register_exception(
    +                OperationException(OperationResponse(code=OperationResponse.NOT_LOGGED))
    +            )
                 return False
             response = self.call_logout(active_account)
             if response.code == OperationResponse.SUCCEED:
                 del self.active_accounts[account.get_login()]
                 return True
             else:
                 match response.code:
    -                case OperationResponse.CONNECTION_ERROR | \
    -                     OperationResponse.UNDEFINED_ERROR | \
    -                     OperationResponse.NOT_LOGGED | \
    -                     OperationResponse.INCORRECT_SESSION | \
    -                     OperationResponse.INCORRECT_RESPONSE:
    +                case (
    +                    OperationResponse.CONNECTION_ERROR
    +                    | OperationResponse.UNDEFINED_ERROR
    +                    | OperationResponse.NOT_LOGGED
    +                    | OperationResponse.INCORRECT_SESSION
    +                    | OperationResponse.INCORRECT_RESPONSE
    +                ):
                         self.register_exception(OperationException(response))
                     case _:
    -                    self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    +                    self.register_exception(
    +                        OperationException(
    +                            code=OperationResponse.INCORRECT_RESPONSE, body=response
    +                        )
    +                    )
             return False

         def register_exception(self, exception: OperationException):
             with self.exceptions_lock:
                 self.exceptions_list.append(exception)
    would reformat src/ru/hse/client/AccountManager.py

    Oh no! 💥 💔 💥
    8 files would be reformatted, 3 files would be left unchanged.

Код завершения: **1**.

## 2. Flake8

    $ flake8 --extend-ignore=CCR001 src
    src/ru/hse/Account.py:1:1: F401 'string' imported but unused
    src/ru/hse/Account.py:15:13: F821 undefined name 'random'
    src/ru/hse/Account.py:31:80: E501 line too long (81 > 79 characters)
    src/ru/hse/Account.py:40:80: E501 line too long (83 > 79 characters)
    src/ru/hse/Account.py:45:80: E501 line too long (82 > 79 characters)
    src/ru/hse/Account.py:47:80: E501 line too long (80 > 79 characters)
    src/ru/hse/Account.py:55:80: E501 line too long (80 > 79 characters)
    src/ru/hse/Account.py:65:80: E501 line too long (82 > 79 characters)
    src/ru/hse/Account.py:67:80: E501 line too long (80 > 79 characters)
    src/ru/hse/Account.py:86:80: E501 line too long (82 > 79 characters)
    src/ru/hse/Account.py:88:80: E501 line too long (80 > 79 characters)
    src/ru/hse/Account.py:91:37: W292 no newline at end of file
    src/ru/hse/IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
    src/ru/hse/IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
    src/ru/hse/IAccountDataSource.py:17:13: W292 no newline at end of file
    src/ru/hse/IAuthorizationSource.py:21:13: W292 no newline at end of file
    src/ru/hse/OperationException.py:9:34: W292 no newline at end of file
    src/ru/hse/OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
    src/ru/hse/OperationResponse.py:3:1: F401 'typing.Union' imported but unused
    src/ru/hse/OperationResponse.py:5:1: F401 'javaobj' imported but unused
    src/ru/hse/OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
    src/ru/hse/OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
    src/ru/hse/OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
    src/ru/hse/OperationResponse.py:69:82: E203 whitespace before ':'
    src/ru/hse/OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
    src/ru/hse/OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
    src/ru/hse/OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
    src/ru/hse/OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
    src/ru/hse/OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
    src/ru/hse/OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
    src/ru/hse/OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
    src/ru/hse/OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
    src/ru/hse/OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
    src/ru/hse/OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
    src/ru/hse/OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
    src/ru/hse/OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
    src/ru/hse/OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
    src/ru/hse/OperationResponse.py:140:106: W292 no newline at end of file
    src/ru/hse/client/AccountManager.py:1:1: F401 'atexit' imported but unused
    src/ru/hse/client/AccountManager.py:2:1: F401 'threading' imported but unused
    src/ru/hse/client/AccountManager.py:4:1: F401 'collections' imported but unused
    src/ru/hse/client/AccountManager.py:5:1: F401 'typing.Dict' imported but unused
    src/ru/hse/client/AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3
    src/ru/hse/client/AccountManager.py:19:80: E501 line too long (93 > 79 characters)
    src/ru/hse/client/AccountManager.py:32:80: E501 line too long (87 > 79 characters)
    src/ru/hse/client/AccountManager.py:34:80: E501 line too long (97 > 79 characters)
    src/ru/hse/client/AccountManager.py:36:80: E501 line too long (93 > 79 characters)
    src/ru/hse/client/AccountManager.py:42:80: E501 line too long (112 > 79 characters)
    src/ru/hse/client/AccountManager.py:48:80: E501 line too long (120 > 79 characters)
    src/ru/hse/client/AccountManager.py:65:80: E501 line too long (115 > 79 characters)
    src/ru/hse/client/AccountManager.py:70:80: E501 line too long (112 > 79 characters)
    src/ru/hse/client/AccountManager.py:76:80: E501 line too long (153 > 79 characters)
    src/ru/hse/client/AccountManager.py:88:59: E225 missing whitespace around operator
    src/ru/hse/client/AccountManager.py:94:80: E501 line too long (115 > 79 characters)
    src/ru/hse/client/AccountManager.py:102:80: E501 line too long (82 > 79 characters)
    src/ru/hse/client/AccountManager.py:106:80: E501 line too long (86 > 79 characters)
    src/ru/hse/client/AccountManager.py:114:80: E501 line too long (102 > 79 characters)
    src/ru/hse/client/AccountManager.py:115:80: E501 line too long (90 > 79 characters)
    src/ru/hse/client/AccountManager.py:126:80: E501 line too long (86 > 79 characters)
    src/ru/hse/client/AccountManager.py:135:80: E501 line too long (102 > 79 characters)
    src/ru/hse/client/AccountManager.py:136:80: E501 line too long (90 > 79 characters)
    src/ru/hse/client/AccountManager.py:142:80: E501 line too long (98 > 79 characters)
    src/ru/hse/client/AccountManager.py:151:80: E501 line too long (98 > 79 characters)
    src/ru/hse/client/AccountManager.py:155:80: E501 line too long (112 > 79 characters)
    src/ru/hse/client/AccountManager.py:159:80: E501 line too long (109 > 79 characters)
    src/ru/hse/client/AccountManager.py:174:80: E501 line too long (121 > 79 characters)
    src/ru/hse/client/AccountManager.py:183:80: E501 line too long (84 > 79 characters)
    src/ru/hse/client/ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
    src/ru/hse/client/ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
    src/ru/hse/client/ApiClient.py:16:80: E501 line too long (86 > 79 characters)
    src/ru/hse/client/ApiClient.py:17:80: E501 line too long (84 > 79 characters)
    src/ru/hse/client/ApiClient.py:31:16: F821 undefined name 'timeout'
    src/ru/hse/client/ApiClient.py:36:80: E501 line too long (81 > 79 characters)
    src/ru/hse/client/ApiClient.py:41:5: E303 too many blank lines (2)
    src/ru/hse/client/ApiClient.py:58:80: E501 line too long (81 > 79 characters)
    src/ru/hse/client/ApiClient.py:69:80: E501 line too long (111 > 79 characters)
    src/ru/hse/client/ApiClient.py:73:80: E501 line too long (81 > 79 characters)
    src/ru/hse/client/ApiClient.py:89:80: E501 line too long (81 > 79 characters)
    src/ru/hse/client/ApiClient.py:95:1: W293 blank line contains whitespace
    src/ru/hse/client/ApiClient.py:114:80: E501 line too long (81 > 79 characters)
    src/ru/hse/client/ApiClient.py:134:80: E501 line too long (81 > 79 characters)
    src/ru/hse/client/ApiClient.py:136:80: W292 no newline at end of file
    src/ru/hse/client/Client.py:11:80: E501 line too long (83 > 79 characters)
    src/ru/hse/client/Client.py:103:28: W292 no newline at end of file

Код завершения: **1**.

## 3. Когнитивная сложность

    $ flake8 --select=CCR001 --max-cognitive-complexity=7 src
    src/ru/hse/Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
    src/ru/hse/Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
    src/ru/hse/Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
    src/ru/hse/OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)

Код завершения: **1**.

## 4. Pyrefly

    $ pyrefly check --config pyrefly.toml --python-interpreter-path .venv/bin/python --min-severity warn
     INFO Checking project configured at `pyrefly.toml`
    ERROR Could not find name `random` [unknown-name]
      --> src/ru/hse/Account.py:15:13
       |
    15 |         r = random.Random(hash(login))
       |             ^^^^^^
       |
    ERROR Cannot set item in `list[None]` [unsupported-operation]
      --> src/ru/hse/Account.py:17:13
       |
    17 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
       |             ^^^^^^^^^^^^^^^^^^^^
       |
      No matching overload found for function `list.__setitem__` called with arguments: (int, str)
      Possible overloads:
      (key: SupportsIndex, value: None, /) -> None [closest match]
      (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | Unknown | None], value: Iterable[None], /) -> None
     WARN This `return` statement is unreachable [unreachable]
      --> src/ru/hse/Account.py:60:13
       |
    60 |             return 42
       |             ---------
       |
    ERROR Expected a callable, got `str` [not-callable]
       --> src/ru/hse/OperationResponse.py:103:20
        |
    103 |             return sb()
        |                    ^^
        |
    ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
      --> src/ru/hse/client/AccountManager.py:52:50
       |
    52 |             response = self.call_register(login, hashed)
       |                                                  ^^^^^^
       |
    ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
      --> src/ru/hse/client/AccountManager.py:65:106
       |
    65 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
       |                                                                                                          ^^^^^^^^
       |
    ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
      --> src/ru/hse/client/AccountManager.py:80:47
       |
    80 |             response = self.call_login(login, hashed)
       |                                               ^^^^^^
       |
    ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
      --> src/ru/hse/client/AccountManager.py:94:106
       |
    94 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
       |                                                                                                          ^^^^^^^^
       |
    ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
       --> src/ru/hse/client/AccountManager.py:142:70
        |
    142 |         response = self.server_auth_data.logout(account.get_login(), account.get_active_session())
        |                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        |
    ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
       --> src/ru/hse/client/AccountManager.py:174:63
        |
    174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
        |                                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        |
    ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
       --> src/ru/hse/client/AccountManager.py:174:64
        |
    174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
        |                                                                ^^^^
        |
    ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
       --> src/ru/hse/client/AccountManager.py:174:107
        |
    174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
        |                                                                                                           ^^^^
        |
    ERROR Could not find name `timeout` [unknown-name]
      --> src/ru/hse/client/ApiClient.py:31:16
       |
    31 |             if timeout == -999:
       |                ^^^^^^^
       |
    ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex | float` in function `time.sleep` [bad-argument-type]
      --> src/ru/hse/client/ApiClient.py:33:28
       |
    33 |                 time.sleep("5")
       |                            ^^^
       |
      Protocol `SupportsIndex` requires attribute `__index__`
    ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
      --> src/ru/hse/client/ApiClient.py:41:9
       |
    41 |     def deposit(self, login, session, amount):
       |         ^^^^^^^
       |
      Got parameter name `amount`, expected `balance`
    ERROR Cannot index into `Collection[OperationException]` [bad-index]
      --> src/ru/hse/client/Client.py:23:19
       |
    23 |             exs = self.account_manager.get_exceptions()[size:]
       |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
       |
      Object of class `Collection` has no attribute `__getitem__`
    ERROR Cannot index into `Collection[OperationException]` [bad-index]
      --> src/ru/hse/client/Client.py:40:19
       |
    40 |             exs = self.account_manager.get_exceptions()[size:]
       |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
       |
      Object of class `Collection` has no attribute `__getitem__`
    ERROR Cannot index into `Collection[OperationException]` [bad-index]
      --> src/ru/hse/client/Client.py:58:19
       |
    58 |             exs = self.account_manager.get_exceptions()[size:]
       |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
       |
      Object of class `Collection` has no attribute `__getitem__`
     INFO 17 errors

Код завершения: **1**.

## 5а. Vulture · src

    $ vulture src
    src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
    src/ru/hse/client/AccountManager.py:1: unused import 'atexit' (90% confidence)
    src/ru/hse/client/AccountManager.py:5: unused import 'Dict' (90% confidence)
    src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence)
    src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence)
    src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
    src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence)
    src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence)
    src/ru/hse/client/Client.py:7: unused class 'Client' (60% confidence)
    src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)
    src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
    src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
    src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence)
    src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence)
    src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
    src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
    src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
    src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
    src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence)
    src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)

Код завершения: **3**.

## 5б. Vulture · src и tests

    $ vulture src tests
    src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
    src/ru/hse/client/AccountManager.py:1: unused import 'atexit' (90% confidence)
    src/ru/hse/client/AccountManager.py:5: unused import 'Dict' (90% confidence)
    src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence)
    src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence)
    src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
    src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence)
    src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence)
    src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)
    src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
    src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
    src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence)
    src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence)
    src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
    src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
    src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
    src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
    src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence)
    src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
    tests/ru/hse/client/TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:26: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76: unused variable 'encodedIncorrect' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:80: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:101: unused variable 'encodedIncorrect' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:105: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:133: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:137: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:138: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:157: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:161: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:162: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:185: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:189: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:190: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:212: unused variable 'manager' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:318: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:324: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:325: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:38: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:69: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:109: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:136: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:137: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:169: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessAccountModuleData.py:249: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:23: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:27: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:48: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:52: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:68: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:72: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:73: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:74: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:92: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:96: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:118: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:122: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:123: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:169: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:170: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:190: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:194: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:195: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:214: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:218: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:219: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:22: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:28: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:44: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:49: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:50: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:78: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:83: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:84: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:107: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:112: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:113: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:129: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:134: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:135: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:136: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:153: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:159: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:160: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:161: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:184: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:190: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:191: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:192: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:193: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:194: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:223: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:228: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:229: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:253: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:259: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:263: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:264: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:265: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:292: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:319: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:320: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:321: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:339: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:347: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:348: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:349: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:351: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:371: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:376: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:377: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:378: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:400: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:407: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:408: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:410: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:437: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:443: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:444: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused variable 'encoded_password' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:477: unused attribute 'side_effect' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:481: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:482: unused attribute 'return_value' (60% confidence)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:483: unused attribute 'return_value' (60% confidence)

Код завершения: **3**.

## 6а. Bandit · src

    $ bandit -r src
    [main]      INFO    profile include tests: None
    [main]      INFO    profile exclude tests: None
    [main]      INFO    cli include tests: None
    [main]      INFO    cli exclude tests: None
    [main]      INFO    running on Python 3.12.9
    Run started:2026-12-09 17:54:57.452115

    Test results:
    >> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
       Severity: Low   Confidence: High
       CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_calls.html#b311-random
       Location: src/ru/hse/Account.py:15:12
    14
    15          r = random.Random(hash(login))
    16          for i in range(len(self._private_key)):

    --------------------------------------------------
    >> Issue: [B403:blacklist] Consider possible security implications associated with pickle module.
       Severity: Low   Confidence: High
       CWE: CWE-502 (https://cwe.mitre.org/data/definitions/502.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_imports.html#b403-import-pickle
       Location: src/ru/hse/OperationResponse.py:2:0
    1   import base64
    2   import pickle
    3   from typing import Any, Optional, Union

    --------------------------------------------------
    >> Issue: [B107:hardcoded_password_default] Possible hardcoded password: ''
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b107_hardcoded_password_default.html
       Location: src/ru/hse/client/AccountManager.py:29:4
    28      @staticmethod
    29      def get_encoded_password(password: str = "") -> Optional[str]:
    30          return f"encoded_{password}" if password else None
    31

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: src/ru/hse/client/AccountManager.py:98:8
    97      def call_register(self, login: str, password: str) -> OperationResponse:
    98          assert self.server_auth_data is not None
    99          response = self.server_auth_data.register(login, password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: src/ru/hse/client/AccountManager.py:118:8
    117     def call_login(self, login: str, password: str) -> OperationResponse:
    118         assert self.server_auth_data is not None
    119         response = self.server_auth_data.login(login, password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: src/ru/hse/client/AccountManager.py:139:8
    138     def call_logout(self, account: Account) -> OperationResponse:
    139         assert self.server_auth_data is not None
    140         if not account.get_active_session():

    --------------------------------------------------
    >> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
       Severity: Low   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_imports.html#b404-import-subprocess
       Location: src/ru/hse/client/ApiClient.py:4:0
    3
    4   import subprocess
    5   import requests

    --------------------------------------------------
    >> Issue: [B113:request_without_timeout] Call to requests without timeout
       Severity: Medium   Confidence: Low
       CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b113_request_without_timeout.html
       Location: src/ru/hse/client/ApiClient.py:25:23
    24          try:
    25              response = requests.post(
    26                  f"{self.connection_uri}/account/withdraw",
    27                  json=json_body,
    28                  headers=headers
    29              )
    30              response.raise_for_status()

    --------------------------------------------------
    >> Issue: [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
       Severity: High   Confidence: High
       CWE: CWE-295 (https://cwe.mitre.org/data/definitions/295.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b501_request_with_no_cert_validation.html
       Location: src/ru/hse/client/ApiClient.py:53:23
    52                  headers=headers,
    53                  verify=False,
    54              )
    55              response.raise_for_status()
    56              return OperationResponse.from_string(response.text)
    57          except requests.ConnectionError as ce:
    58              return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
    59          except Exception as e:

    --------------------------------------------------
    >> Issue: [B113:request_without_timeout] Call to requests without timeout
       Severity: Medium   Confidence: Low
       CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b113_request_without_timeout.html
       Location: src/ru/hse/client/ApiClient.py:49:23
    48          try:
    49              response = requests.post(
    50                  f"{self.connection_uri}/account/deposit",
    51                  json=json_body,
    52                  headers=headers,
    53                  verify=False,
    54              )
    55              response.raise_for_status()

    --------------------------------------------------
    >> Issue: [B113:request_without_timeout] Call to requests without timeout
       Severity: Medium   Confidence: Low
       CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b113_request_without_timeout.html
       Location: src/ru/hse/client/ApiClient.py:69:23
    68          try:
    69              response = requests.post(f"{self.connection_uri}/account/balance", json=json_body, headers=headers)
    70              response.raise_for_status()

    --------------------------------------------------
    >> Issue: [B113:request_without_timeout] Call to requests without timeout
       Severity: Medium   Confidence: Low
       CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b113_request_without_timeout.html
       Location: src/ru/hse/client/ApiClient.py:81:23
    80          try:
    81              response = requests.post(
    82                  f"{self.connection_uri}/register",
    83                  json=data,
    84                  headers=headers
    85              )
    86              response.raise_for_status()

    --------------------------------------------------
    >> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
       Severity: High   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b602_subprocess_popen_with_shell_equals_true.html
       Location: src/ru/hse/client/ApiClient.py:94:15
    93      def ping_server(self, host: str):
    94          return subprocess.Popen(f"ping -1 {host}", shell=True)
    95

    --------------------------------------------------
    >> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
       Severity: High   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b602_subprocess_popen_with_shell_equals_true.html
       Location: src/ru/hse/client/ApiClient.py:97:15
    96      def ping(self, host: str, retry_count: int) -> bool:
    97          proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
    98          return proc.wait() == 0

    --------------------------------------------------
    >> Issue: [B113:request_without_timeout] Call to requests without timeout
       Severity: Medium   Confidence: Low
       CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b113_request_without_timeout.html
       Location: src/ru/hse/client/ApiClient.py:105:23
    104         try:
    105             response = requests.post(
    106                 f"{self.connection_uri}/login",
    107                 json=data,
    108                 headers=headers
    109             )
    110

    --------------------------------------------------
    >> Issue: [B113:request_without_timeout] Call to requests without timeout
       Severity: Medium   Confidence: Low
       CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b113_request_without_timeout.html
       Location: src/ru/hse/client/ApiClient.py:125:23
    124         try:
    125             response = requests.post(
    126                 f"{self.connection_uri}/account/logout",
    127                 json=json_body,
    128                 headers=headers
    129             )
    130

    --------------------------------------------------

    Code scanned:
        Total lines of code: 607
        Total lines skipped (#nosec): 0
        Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

    Run metrics:
        Total issues (by severity):
                Undefined: 0
                Low: 7
                Medium: 6
                High: 3
        Total issues (by confidence):
                Undefined: 0
                Low: 6
                Medium: 1
                High: 9
    Files skipped (0):

Код завершения: **1**.

## 6б. Bandit · tests

    $ bandit -r tests
    [main]      INFO    profile include tests: None
    [main]      INFO    profile exclude tests: None
    [main]      INFO    cli include tests: None
    [main]      INFO    cli exclude tests: None
    [main]      INFO    running on Python 3.12.9
    Run started:2026-12-09 17:54:57.541623

    Test results:
    >> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
       Severity: Low   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_imports.html#b404-import-subprocess
       Location: tests/ru/hse/client/TestServerClientSystem.py:5:0
    4   import pytest
    5   from subprocess import Popen, PIPE
    6   from pathlib import Path

    --------------------------------------------------
    >> Issue: [B607:start_process_with_partial_path] Starting a process with a partial executable path
       Severity: Low   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b607_start_process_with_partial_path.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:35:18
    34
    35          process = Popen(
    36              ["java", "-jar", jar_path.name],
    37              cwd=str(server_dir),
    38              stdin=PIPE,
    39              stdout=PIPE,
    40              stderr=PIPE,
    41              text=True,
    42          )
    43

    --------------------------------------------------
    >> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
       Severity: Low   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b603_subprocess_without_shell_equals_true.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:35:18
    34
    35          process = Popen(
    36              ["java", "-jar", jar_path.name],
    37              cwd=str(server_dir),
    38              stdin=PIPE,
    39              stdout=PIPE,
    40              stderr=PIPE,
    41              text=True,
    42          )
    43

    --------------------------------------------------
    >> Issue: [B110:try_except_pass] Try, Except, Pass detected.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b110_try_except_pass.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:53:8
    52                  process.stdin.flush()
    53          except Exception:
    54              pass
    55

    --------------------------------------------------
    >> Issue: [B110:try_except_pass] Try, Except, Pass detected.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b110_try_except_pass.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:65:16
    64                      process.kill()
    65                  except Exception:
    66                      pass
    67

    --------------------------------------------------
    >> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
       Severity: Low   Confidence: High
       CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_calls.html#b311-random
       Location: tests/ru/hse/client/TestServerClientSystem.py:73:21
    72          #arrange
    73          rand_value = randint(0, 2000)
    74          login = f"loginRegisterCorrect_{rand_value}"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:80:8
    79          #assert
    80          assert account is not None
    81          assert account.active_session

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:81:8
    80          assert account is not None
    81          assert account.active_session
    82

    --------------------------------------------------
    >> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
       Severity: Low   Confidence: High
       CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_calls.html#b311-random
       Location: tests/ru/hse/client/TestServerClientSystem.py:87:21
    86          #arrange
    87          rand_value = randint(0, 2000)
    88          login = f"loginCorrectForRelogin_{rand_value}"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:96:8
    95          #assert
    96          assert account is not None
    97          assert account.active_session

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerClientSystem.py:97:8
    96          assert account is not None
    97          assert account.active_session
    98

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:20:27
    19          correct_login = "user"
    20          correct_password = "somePassword"
    21          encoded_password = AccountManager.get_encoded_password(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:35:8
    34          #assert
    35          assert account is not None, "Account is null after succeed login"
    36          assert account.active_session == correct_session, "Account session is incorrect"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:36:8
    35          assert account is not None, "Account is null after succeed login"
    36          assert account.active_session == correct_session, "Account session is incorrect"
    37          assert len(account_manager.get_exceptions()) == 0, "Exceptions should be empty after successful login"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:37:8
    36          assert account.active_session == correct_session, "Account session is incorrect"
    37          assert len(account_manager.get_exceptions()) == 0, "Exceptions should be empty after successful login"
    38

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:42:29
    41          correct_login = "user"
    42          incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
    43          encodedIncorrect = AccountManager.get_encoded_password(incorrect_password) if hasattr(AccountManager,

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:62:8
    61          #assert
    62          assert account is None, "Account is not null after login with invalid credentials"
    63          assert len(exceptions) == 1, "AccountManager contains 0 or >1 exceptions after incorrect credentials login"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:63:8
    62          assert account is None, "Account is not null after login with invalid credentials"
    63          assert len(exceptions) == 1, "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
    64

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:67:12
    66              response = exc.response
    67              assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD, "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
    68              assert response.body is None, "Response body is not null after incorrect credentials call of login"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:68:12
    67              assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD, "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
    68              assert response.body is None, "Response body is not null after incorrect credentials call of login"
    69          else:

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:75:29
    74          correct_login = "user"
    75          incorrect_password = "somePassword"
    76          encodedIncorrect = "mocked_encoded"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:91:8
    90          # Asserts
    91          assert account is None, "Account не должен быть создан при уже существующей авторизации"
    92          assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:92:8
    91          assert account is None, "Account не должен быть создан при уже существующей авторизации"
    92          assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
    93          assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:93:8
    92          assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
    93          assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"
    94          assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:94:8
    93          assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"
    94          assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"
    95          assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Неверный код ошибки ALREADY_LOGGED"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:95:8
    94          assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"
    95          assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Неверный код ошибки ALREADY_LOGGED"
    96

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:100:29
    99          correct_login = "user"
    100         incorrect_password = "somePassword"
    101         encodedIncorrect = "mocked_encoded"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:119:8
    118         # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
    119         assert account is None, "Account is not null after already logged state from local cache for login"
    120         assert len(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:120:8
    119         assert account is None, "Account is not null after already logged state from local cache for login"
    120         assert len(
    121             exceptions) == 1, "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
    122         assert isinstance(exc,

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:122:8
    121             exceptions) == 1, "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
    122         assert isinstance(exc,
    123                           OperationException), "Response is null after already logged state from local cache for login"
    124         assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:124:8
    123                           OperationException), "Response is null after already logged state from local cache for login"
    124         assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"
    125         assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Response code is not ALREADY LOGGED after already logged state from local cache for login"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125:8
    124         assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"
    125         assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Response code is not ALREADY LOGGED after already logged state from local cache for login"
    126

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:132:27
    131         correct_login = "user"
    132         correct_password = "somePassword"
    133         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:148:8
    147         # assert
    148         assert logout_result is True, "False returned after succeed call of logout on correct state and credentials"
    149         assert len(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:149:8
    148         assert logout_result is True, "False returned after succeed call of logout on correct state and credentials"
    149         assert len(
    150             account_manager.get_exceptions()) == 0, "Exceptions happens during succeed call of logout on correct state and credentials"
    151

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:156:27
    155         correct_login = "user"
    156         correct_password = "somePassword"
    157         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:173:8
    172         # assert
    173         assert logout_result is False, "Logout result is true for not_logged code from remote server during logout"
    174         assert len(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:174:8
    173         assert logout_result is False, "Logout result is true for not_logged code from remote server during logout"
    174         assert len(
    175             account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for not_logged code from remote server during logout"
    176         assert exc.response is not None, "Response is null for not_logged code from remote server during logout"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:176:8
    175             account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for not_logged code from remote server during logout"
    176         assert exc.response is not None, "Response is null for not_logged code from remote server during logout"
    177         assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:177:8
    176         assert exc.response is not None, "Response is null for not_logged code from remote server during logout"
    177         assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"
    178         assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED not_logged code from remote server during logout"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:178:8
    177         assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"
    178         assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED not_logged code from remote server during logout"
    179

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:184:27
    183         correct_login = "user"
    184         correct_password = "somePassword"
    185         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:202:8
    201         # assert
    202         assert logout_result is False, "Logout result is true for logout call with no account in cache"
    203         assert len(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:203:8
    202         assert logout_result is False, "Logout result is true for logout call with no account in cache"
    203         assert len(
    204             account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for logout call with no account in cache"
    205         assert exc.response is not None, "Response is null for logout call with no account in cache"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:205:8
    204             account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for logout call with no account in cache"
    205         assert exc.response is not None, "Response is null for logout call with no account in cache"
    206         assert exc.response.body is None, "Response body is not null for logout call with no account in cache"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:206:8
    205         assert exc.response is not None, "Response is null for logout call with no account in cache"
    206         assert exc.response.body is None, "Response body is not null for logout call with no account in cache"
    207         assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED for logout call with no account in cache"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:207:8
    206         assert exc.response.body is None, "Response body is not null for logout call with no account in cache"
    207         assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED for logout call with no account in cache"
    208

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:220:8
    219         exc = excinfo.value
    220         assert exc is not None, "Exception is null after account manager init with first null argument"
    221         assert exc.response is not None, "Exception response is null after account manager init with first null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:221:8
    220         assert exc is not None, "Exception is null after account manager init with first null argument"
    221         assert exc.response is not None, "Exception response is null after account manager init with first null argument"
    222         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:222:8
    221         assert exc.response is not None, "Exception response is null after account manager init with first null argument"
    222         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
    223             "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
    224         assert exc.response.body is None, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:224:8
    223             "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
    224         assert exc.response.body is None, \
    225             "Exception response body is not null after account manager init with first null argument"
    226

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:235:8
    234         exc = excinfo.value
    235         assert exc is not None, "Exception is null after account manager init with second null argument"
    236         assert exc.response is not None, "Exception response is null after account manager init with second null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:236:8
    235         assert exc is not None, "Exception is null after account manager init with second null argument"
    236         assert exc.response is not None, "Exception response is null after account manager init with second null argument"
    237         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:237:8
    236         assert exc.response is not None, "Exception response is null after account manager init with second null argument"
    237         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
    238             "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
    239         assert exc.response.body is None, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:239:8
    238             "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
    239         assert exc.response.body is None, \
    240             "Exception response body is not null after account manager init with second null argument"
    241

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:250:8
    249         exc = excinfo.value
    250         assert exc is not None, "Exception is null after account manager init with both null arguments"
    251         assert exc.response is not None, "Exception response is null after account manager init with both null arguments"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:251:8
    250         assert exc is not None, "Exception is null after account manager init with both null arguments"
    251         assert exc.response is not None, "Exception response is null after account manager init with both null arguments"
    252         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:252:8
    251         assert exc.response is not None, "Exception response is null after account manager init with both null arguments"
    252         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
    253             "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
    254         assert exc.response.body is None, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:254:8
    253             "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
    254         assert exc.response.body is None, \
    255             "Exception response body is not null after account manager init with both null arguments"
    256

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:269:8
    268         # Assert
    269         assert account is None, "Account is not null after login call with first null argument"
    270         assert len(exceptions) == 1, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:270:8
    269         assert account is None, "Account is not null after login call with first null argument"
    270         assert len(exceptions) == 1, \
    271             "There are 0 or >1 exceptions after login call with first null argument"
    272         assert exc.response is not None, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:272:8
    271             "There are 0 or >1 exceptions after login call with first null argument"
    272         assert exc.response is not None, \
    273             "Exception response is null after login call with first null argument"
    274         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:274:8
    273             "Exception response is null after login call with first null argument"
    274         assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
    275             "Exception response code is not NULL ARGUMENT after login call with first null argument"
    276         assert exc.response.body is None, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:276:8
    275             "Exception response code is not NULL ARGUMENT after login call with first null argument"
    276         assert exc.response.body is None, \
    277             "Exception response body is not null after login call with first null argument"
    278

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:290:8
    289         # assert
    290         assert account is None, "Account is not null after login call with second null argument"
    291         assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:291:8
    290         assert account is None, "Account is not null after login call with second null argument"
    291         assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"
    292         assert exc.response is not None, "Exception response is null after login call with second null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:292:8
    291         assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"
    292         assert exc.response is not None, "Exception response is null after login call with second null argument"
    293         assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:293:8
    292         assert exc.response is not None, "Exception response is null after login call with second null argument"
    293         assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"
    294         assert exc.response.body is None, "Exception response body is not null after login call with second null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:294:8
    293         assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"
    294         assert exc.response.body is None, "Exception response body is not null after login call with second null argument"
    295

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:307:8
    306         # assert
    307         assert not logout_result, "Logout result is true after logout call with null argument"
    308         assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:308:8
    307         assert not logout_result, "Logout result is true after logout call with null argument"
    308         assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"
    309         assert exc.response is not None, "Exception response is null after logout call with null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:309:8
    308         assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"
    309         assert exc.response is not None, "Exception response is null after logout call with null argument"
    310         assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:310:8
    309         assert exc.response is not None, "Exception response is null after logout call with null argument"
    310         assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"
    311         assert exc.response.body is None, "Exception response body is not null after logout call with null argument"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:311:8
    310         assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"
    311         assert exc.response.body is None, "Exception response body is not null after logout call with null argument"
    312

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:317:27
    316         correct_login = "user"
    317         correct_password = "somePassword"
    318         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:338:8
    337         # assert
    338         assert not logout_result, "logout result is true for logout call with server answer INCORRECT SESSION"
    339         assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:339:8
    338         assert not logout_result, "logout result is true for logout call with server answer INCORRECT SESSION"
    339         assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
    340         assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:340:8
    339         assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
    340         assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"
    341         assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:341:8
    340         assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"
    341         assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
    342         assert exc.response.body is None, "Exception response body is not null for logout call with server answer INCORRECT SESSION"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:342:8
    341         assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
    342         assert exc.response.body is None, "Exception response body is not null for logout call with server answer INCORRECT SESSION"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:27:8
    26          #assert
    27          assert response is not None, "Deposit function return is null for connection error"
    28          assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:28:8
    27          assert response is not None, "Deposit function return is null for connection error"
    28          assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"
    29          assert response.body is None, "Body should be null for connection error"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:29:8
    28          assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"
    29          assert response.body is None, "Body should be null for connection error"
    30

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:49:8
    48          #assert
    49          assert response is not None, "Response is null for correct deposit"
    50          assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:50:8
    49          assert response is not None, "Response is null for correct deposit"
    50          assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"
    51          assert response.body is not None, "Response data field is null for correct deposit"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:51:8
    50          assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"
    51          assert response.body is not None, "Response data field is null for correct deposit"
    52          assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:52:8
    51          assert response.body is not None, "Response data field is null for correct deposit"
    52          assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"
    53          assert math.isclose(response.body, delta_correct,

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:53:8
    52          assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"
    53          assert math.isclose(response.body, delta_correct,
    54                              rel_tol=1e-3), "Returned balance after correct deposit is not equal to value added by deposit"
    55

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:81:8
    80          code_message = OperationResponse.code_to_error_message(exception_code)
    81          assert response is not None, f"Response is null on deposit with system code({code_message})"
    82          assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:82:8
    81          assert response is not None, f"Response is null on deposit with system code({code_message})"
    82          assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"
    83          assert response.body is None, f"Reponse data field is not null for server code where it needs to be so({code_message})"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:83:8
    82          assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"
    83          assert response.body is None, f"Reponse data field is not null for server code where it needs to be so({code_message})"
    84

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:97:8
    96          #assert
    97          assert response is not None, "Response is not null for withdraw on not connected account"
    98          assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:98:8
    97          assert response is not None, "Response is not null for withdraw on not connected account"
    98          assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"
    99          assert response.body is None, "Response code is not null for withdraw on not connected account"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:99:8
    98          assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"
    99          assert response.body is None, "Response code is not null for withdraw on not connected account"
    100

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:120:8
    119         # Assert
    120         assert response is not None, "Response is null for too-much call on withdraw"
    121         assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:121:8
    120         assert response is not None, "Response is null for too-much call on withdraw"
    121         assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"
    122         assert math.isclose(response.body, init_balance,

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:122:8
    121         assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"
    122         assert math.isclose(response.body, init_balance,
    123                             rel_tol=1e-3), "Response data is not a start balance for NO_MONEY on too-much withdraw"
    124

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:149:8
    148         #assert
    149         assert response is not None, "Response is null for correct withdraw"
    150         assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:150:8
    149         assert response is not None, "Response is null for correct withdraw"
    150         assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"
    151         assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:151:8
    150         assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"
    151         assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"
    152         assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:152:8
    151         assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"
    152         assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"
    153         assert math.isclose(response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3), \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:153:8
    152         assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"
    153         assert math.isclose(response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3), \
    154             "Withdraw result is not equal to deposit-withdraw for correct withdraw"
    155

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:180:8
    179         #assert
    180         assert response is not None, (
    181             f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
    182         )
    183         assert response.code == exception_code, (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:183:8
    182         )
    183         assert response.code == exception_code, (
    184             f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
    185         )
    186         assert response.body is None, (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:186:8
    185         )
    186         assert response.body is None, (
    187             f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
    188         )
    189

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:201:8
    200         #assert
    201         assert response is not None, (
    202             "Response is null for getBalance on not connected account"
    203         )
    204         assert response.code == OperationResponse.CONNECTION_ERROR, (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:204:8
    203         )
    204         assert response.code == OperationResponse.CONNECTION_ERROR, (
    205             f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
    206         )
    207         assert response.body is None, (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:207:8
    206         )
    207         assert response.body is None, (
    208             "Response data body should be None when no dataSource initialized"
    209         )
    210

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:228:8
    227
    228         assert response is not None, "Response is null for correct getBalance"
    229         assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:229:8
    228         assert response is not None, "Response is null for correct getBalance"
    229         assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"
    230         assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:230:8
    229         assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"
    230         assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"
    231         assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:231:8
    230         assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"
    231         assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"
    232         assert math.isclose(response.body, init_balance,

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:232:8
    231         assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"
    232         assert math.isclose(response.body, init_balance,
    233                             rel_tol=1e-3), "Response data is not equal to balance according to correct getBalance"
    234

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:260:8
    259         #assert
    260         assert response is not None, f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
    261         assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:261:8
    260         assert response is not None, f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
    261         assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
    262         assert response.body is None, f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:262:8
    261         assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
    262         assert response.body is None, f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
    263

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:272:8
    271         #assert
    272         assert correct_login == account.get_login(), "account login is not equal to passed throw constructor"

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:22:27
    21          correct_login = "someLogin"
    22          correct_password = "somePassword"
    23          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:36:8
    35          #assert
    36          assert account is not None, "Account is null after succeed login"
    37          assert account.active_session == session_id, "Active session incorrect after correct login"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:37:8
    36          assert account is not None, "Account is null after succeed login"
    37          assert account.active_session == session_id, "Active session incorrect after correct login"
    38

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:47:27
    46          correct_login = "someLogin"
    47          correct_password = "somePassword"
    48          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:62:8
    61          #assert
    62          assert excinfo.value.response.code == exception_code, "Exception code is not relevant to server answer"
    63

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:67:27
    66          correct_login = "someLogin"
    67          correct_password = "somePassword"
    68          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:86:8
    85          #assert
    86          assert a is not None, "Login - logout - login sequence needs to be succeed but it is not"
    87

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:91:27
    90          correct_login = "someLogin"
    91          correct_password = "somePassword"
    92          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:111:8
    110         exc = excinfo.value
    111         assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Logout failed after succeed local login"
    112

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:117:27
    116         correct_login = "someLogin"
    117         correct_password = "somePassword"
    118         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:136:8
    135         #assert
    136         assert exc is not None, "server returned not logged logout is not resulted by non-empty exeption"
    137         assert exc.response is not None, "server returned not logged logout causes null response"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:137:8
    136         assert exc is not None, "server returned not logged logout is not resulted by non-empty exeption"
    137         assert exc.response is not None, "server returned not logged logout causes null response"
    138         assert exc.response.code == OperationResponse.NOT_LOGGED, "server returned not logged logout causes non NOT LOGGER return code"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:138:8
    137         assert exc.response is not None, "server returned not logged logout causes null response"
    138         assert exc.response.code == OperationResponse.NOT_LOGGED, "server returned not logged logout causes non NOT LOGGER return code"
    139

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:143:27
    142         correct_login = "someLogin"
    143         correct_password = "somePassword"
    144         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:157:8
    156         exc = exc_info.value
    157         assert exc is not None, "not logged logout is not resulted by non-empty exeption"
    158         assert exc.response is not None, "not logged logout causes null response"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:158:8
    157         assert exc is not None, "not logged logout is not resulted by non-empty exeption"
    158         assert exc.response is not None, "not logged logout causes null response"
    159         assert exc.response.code == OperationResponse.NOT_LOGGED, "not logged logout causes non NOT LOGGER return code"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:159:8
    158         assert exc.response is not None, "not logged logout causes null response"
    159         assert exc.response.code == OperationResponse.NOT_LOGGED, "not logged logout causes non NOT LOGGER return code"
    160

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:164:27
    163         correct_login = "someLogin"
    164         correct_password = "somePassword"
    165         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:180:8
    179         # assert
    180         assert result is True, "Logout not succeed but it tends to be so"
    181

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:189:27
    188         correct_login = "someLogin"
    189         correct_password = "somePassword"
    190         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:207:8
    206         exc = exc_info.value
    207         assert exc.response is not None, "Exception responce object is null after incorrect login"
    208         assert exc.response.code == exception_code, "Exception code is not relevant to server answer"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:208:8
    207         assert exc.response is not None, "Exception responce object is null after incorrect login"
    208         assert exc.response.code == exception_code, "Exception code is not relevant to server answer"
    209

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:213:27
    212         correct_login = "someLogin"
    213         correct_password = "somePassword"
    214         encoded_password = AccountManager.get_encoded_password(correct_password)  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:236:8
    235         #assert
    236         assert exc is not None, "second attempt logout is not resulted by non-empty exeption"
    237         assert exc.response is not None, "second attempt logout causes null response"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:237:8
    236         assert exc is not None, "second attempt logout is not resulted by non-empty exeption"
    237         assert exc.response is not None, "second attempt logout causes null response"
    238         assert exc.response.code == OperationResponse.NOT_LOGGED, "second attempt logout causes non NOT LOGGER return code"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:238:8
    237         assert exc.response is not None, "second attempt logout causes null response"
    238         assert exc.response.code == OperationResponse.NOT_LOGGED, "second attempt logout causes non NOT LOGGER return code"

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:21:27
    20          correct_login = "someLogin"
    21          correct_password = "somePassword"
    22          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:38:8
    37          #assert (сохраняем оригинальный текст)
    38          assert start_balance == ret_balance, "Start balance not equal to expected one"
    39

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:43:27
    42          correct_login = "someLogin"
    43          correct_password = "somePassword"
    44          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:66:8
    65          #assert (сохраняем оригинальный текст)
    66          assert exc.response is not None, "Exception responce is null during incorrect getBalance"
    67          assert exc.response.code == OperationResponse.NOT_LOGGED, "Exception code is not relevant to server answer during incorrect getBalance"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:67:8
    66          assert exc.response is not None, "Exception responce is null during incorrect getBalance"
    67          assert exc.response.code == OperationResponse.NOT_LOGGED, "Exception code is not relevant to server answer during incorrect getBalance"
    68

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:77:27
    76          correct_login = "someLogin"
    77          correct_password = "somePassword"
    78          encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:100:8
    99              exception_code)  # сохраняем оригинальное имя метода codeToErrorMessage как есть
    100         assert exc.response is not None, f"Exception responce is null during exceptio({error_message}) on getBalance"
    101         assert exc.response.code == exception_code, f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:101:8
    100         assert exc.response is not None, f"Exception responce is null during exceptio({error_message}) on getBalance"
    101         assert exc.response.code == exception_code, f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
    102

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:106:27
    105         correct_login = "someLogin"
    106         correct_password = "somePassword"
    107         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:123:8
    122         #assert
    123         assert ret_balance == delta_correct_deposit, "returned balance after correct deposit not equal to expected one"
    124

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:128:27
    127         correct_login = "someLogin"
    128         correct_password = "somePassword"
    129         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:147:8
    146         #assert
    147         assert ret_balance == delta_correct_deposit, "getBalance after correct deposit not equal to expected one"
    148

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:152:27
    151         correct_login = "someLogin"
    152         correct_password = "somePassword"
    153         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:176:8
    175         #assert
    176         assert exc.response is not None, "Exception responce is null for exception on incorrect deposit"
    177         assert exc.response.code == OperationResponse.NOT_LOGGED, (

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:177:8
    176         assert exc.response is not None, "Exception responce is null for exception on incorrect deposit"
    177         assert exc.response.code == OperationResponse.NOT_LOGGED, (
    178             "Exception code is not relevant to server answer for exception on incorrect deposit")
    179

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:183:27
    182         correct_login = "someLogin"
    183         correct_password = "somePassword"
    184         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:212:8
    211         # assert
    212         assert start_balance == balance_after, "After not logged deposit balance was changed"
    213

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:222:27
    221         correct_login = "someLogin"
    222         correct_password = "somePassword"
    223         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:242:8
    241         # assert
    242         assert exception_code == exc.response.code, "Exception code is not relevant to server answer"
    243

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:252:27
    251         correct_login = "someLogin"
    252         correct_password = "somePassword"
    253         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:281:8
    280         # assert
    281         assert start_balance == balance_after_deposit, "After unsucceed not logged deposit balance was changed"
    282

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:286:27
    285         correct_login = "someLogin"
    286         correct_password = "somePassword"
    287         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:306:8
    305         # assert
    306         assert exception.response is not None, "Response is null for no-money call of withdraw"
    307         assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:307:8
    306         assert exception.response is not None, "Response is null for no-money call of withdraw"
    307         assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"
    308         assert exception.response.body == initial_balance, "Response body does not contain initial balance for no-money call of withdraw"

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:308:8
    307         assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"
    308         assert exception.response.body == initial_balance, "Response body does not contain initial balance for no-money call of withdraw"
    309

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:313:27
    312         correct_login = "someLogin"
    313         correct_password = "somePassword"
    314         session_id = 1

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:333:8
    332         # assert
    333         assert actual_balance == deposit_amount - withdraw_amount, "Incorrect balance after successful withdraw"
    334

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:338:27
    337         correct_login = "someLogin"
    338         correct_password = "somePassword"
    339         encoded_password = AccountManager.get_encoded_password(

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:364:8
    363         #assert (сохранён оригинальный assert-текст)
    364         assert ret_balance == (
    365                     delta_deposit - delta_withdraw), "getBalance after correct withdraw not equal to expected one"
    366

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:370:27
    369         correct_login = "someLogin"
    370         correct_password = "somePassword"
    371         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:392:8
    391         #assert
    392         assert exc.response is not None, "Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
    393         assert exc.response.code == OperationResponse.NOT_LOGGED, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:393:8
    392         assert exc.response is not None, "Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
    393         assert exc.response.code == OperationResponse.NOT_LOGGED, \
    394             "Exception code is not relevant to server answer after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
    395

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:399:27
    398         correct_login = "someLogin"
    399         correct_password = "somePassword"
    400         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:426:8
    425         #assert
    426         assert balance_after == start_balance, "After not logged withdraw balance was changed"
    427

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:436:27
    435         correct_login = "someLogin"
    436         correct_password = "somePassword"
    437         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:457:8
    456         # assert
    457         assert exc.response is not None, \
    458             f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
    459         assert exc.response.code == exception_code, \

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:459:8
    458             f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
    459         assert exc.response.code == exception_code, \
    460             f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
    461

    --------------------------------------------------
    >> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:470:27
    469         correct_login = "someLogin"
    470         correct_password = "somePassword"
    471         encoded_password = AccountManager.get_encoded_password(correct_password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
       Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:499:8
    498         # assert
    499         assert balance_after_withdraw == start_balance, \
    500             "After not logged withdraw the balance was changed"

    --------------------------------------------------

    Code scanned:
        Total lines of code: 937
        Total lines skipped (#nosec): 0
        Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

    Run metrics:
        Total issues (by severity):
                Undefined: 0
                Low: 182
                Medium: 0
                High: 0
        Total issues (by confidence):
                Undefined: 0
                Low: 0
                Medium: 33
                High: 149
    Files skipped (0):

Код завершения: **1**.

## 7. Pytest

    $ .venv/bin/python -m pytest -q
    FFF..FFFF......FFFFFFFFFFFFFFFFFFF...FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF  [100%]
    =================================== FAILURES ===================================
    _____________ TestServerClientSystem.test_client_register_success ______________

    self = <TestServerClientSystem.TestServerClientSystem object at 0x10974e660>

        def test_client_register_success(self):
            #arrange
            rand_value = randint(0, 2000)
            login = f"loginRegisterCorrect_{rand_value}"

            #act
    >       account = self.client.register(login, "somePassword")

    tests/ru/hse/client/TestServerClientSystem.py:77:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:21: in register
        account = self.account_manager.register(login, password)
    src/ru/hse/client/AccountManager.py:52: in register
        response = self.call_register(login, hashed)
    src/ru/hse/client/AccountManager.py:103: in call_register
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x103b01a30>
    login = 'loginRegisterCorrect_498'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _______________ TestServerClientSystem.test_client_login_success _______________

    self = <TestServerClientSystem.TestServerClientSystem object at 0x1094ff770>

        def test_client_login_success(self):
            #arrange
            rand_value = randint(0, 2000)
            login = f"loginCorrectForRelogin_{rand_value}"
    >       account = self.client.register(login, "somePassword")

    tests/ru/hse/client/TestServerClientSystem.py:89:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:21: in register
        account = self.account_manager.register(login, password)
    src/ru/hse/client/AccountManager.py:52: in register
        response = self.call_register(login, hashed)
    src/ru/hse/client/AccountManager.py:103: in call_register
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x109543d70>
    login = 'loginCorrectForRelogin_5'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _____________ TestServerlessAccountManagerAuth.test_login_success ______________

    self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x109c97260>

        def test_login_success(self):
            #arrange
            correct_login = "user"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(
                correct_password)  # Предположим, что метод существует в классе или импортирован
            correct_session = 1

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)

            #arrange_2
            account_manager = AccountManager(self.auth_source, self.data_source)

            #act
    >       account = account_manager.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:32:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x1095430b0>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____ TestServerlessAccountManagerAuth.test_call_login_already_logged_local _____

    self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x109ddc7a0>

        def test_call_login_already_logged_local(self):
            #arrange
            correct_login = "user"
            incorrect_password = "somePassword"
            encodedIncorrect = "mocked_encoded"
            correct_session = 1

            #record
            self.auth_source.login.side_effect = [
                OperationResponse(OperationResponse.SUCCEED, correct_session),
                OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session)]

            #arrange_2
            account_manager = AccountManager(self.auth_source, self.data_source)
    >       account_manager.login(correct_login, incorrect_password)

    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:111:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x109f226c0>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _____________ TestServerlessAccountManagerAuth.test_logout_success _____________

    self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x109ddc8f0>

        def test_logout_success(self):
            # arrange
            correct_login = "user"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            correct_session = 1

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)

            # arrange_2
            account_manager = AccountManager(self.auth_source, self.data_source)
    >       account = account_manager.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:142:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x109fb3d40>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ________ TestServerlessAccountManagerAuth.test_logout_not_logged_remote ________

    self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x109ddca40>

        def test_logout_not_logged_remote(self):
            # arrange
            correct_login = "user"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            correct_session = 1

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)

            # arrange_2
            account_manager = AccountManager(self.auth_source, self.data_source)
    >       account = account_manager.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:166:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x109f876b0>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ________ TestServerlessAccountManagerAuth.test_logout_not_logged_local _________

    self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x109ddcb90>

        def test_logout_not_logged_local(self):
            # arrange
            correct_login = "user"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            correct_session = 1

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)

            # arrange_2
            account_manager = AccountManager(self.auth_source, self.data_source)
    >       account = account_manager.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:194:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x1094ff2f0>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ________ TestServerlessAccountManagerAuth.test_logout_incorrect_session ________

    self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x109ddd760>

        def test_logout_incorrect_session(self):
            # arrange
            correct_login = "user"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            correct_session = 1
            incorrect_session = 9
            delta_correct_deposit = 100.0

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.INCORRECT_SESSION, None)

            # arrange_2
            account_manager = AccountManager(self.auth_source, self.data_source)
    >       account = account_manager.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:329:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f144ad0>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____________ TestServerlessAccountModuleData.test_deposit_no_source ____________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109dddd90>

        def test_deposit_no_source(self):
            #arrange
            correct_login = "user"
            correct_session = 1
            delta_correct = 100.0
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:20:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f135af0>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _____________ TestServerlessAccountModuleData.test_deposit_success _____________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109dddf40>

        def test_deposit_success(self):
            #arrange
            correct_login = "user"
            correct_session = 1
            delta_correct = 100.0

            #record
            self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct)

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:41:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f1c3470>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    __________ TestServerlessAccountModuleData.test_deposit_exceptions[2] __________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109dddc70>
    exception_code = 2

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_deposit_exceptions(self, exception_code):
            #arrange
            correct_login = "user"
            correct_session = 1
            delta_correct = 100.0

            #record
            self.data_source.deposit.return_value = OperationResponse(exception_code, None)

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:72:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f1bb770>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _________ TestServerlessAccountModuleData.test_deposit_exceptions[11] __________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109dde2a0>
    exception_code = 11

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_deposit_exceptions(self, exception_code):
            #arrange
            correct_login = "user"
            correct_session = 1
            delta_correct = 100.0

            #record
            self.data_source.deposit.return_value = OperationResponse(exception_code, None)

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:72:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f1b88c0>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    __________ TestServerlessAccountModuleData.test_deposit_exceptions[5] __________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109dde360>
    exception_code = 5

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_deposit_exceptions(self, exception_code):
            #arrange
            correct_login = "user"
            correct_session = 1
            delta_correct = 100.0

            #record
            self.data_source.deposit.return_value = OperationResponse(exception_code, None)

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:72:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f177f50>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ___________ TestServerlessAccountModuleData.test_withdraw_no_source ____________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109dde4e0>

        def test_withdraw_no_source(self):
            #arrange
            correct_login = "user"
            correct_session = 1
            delta_withdraw = 100.0
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:90:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f17fd40>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____________ TestServerlessAccountModuleData.test_withdraw_no_money ____________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109dde690>

        def test_withdraw_no_money(self):
            #arrange
            correct_login = "user"
            correct_session = 1
            init_balance = 50.0
            delta_too_much_withdraw = 100.0

            #record
            self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY, init_balance)

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:112:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f15b710>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____________ TestServerlessAccountModuleData.test_withdraw_success _____________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109dde840>

        def test_withdraw_success(self):
            #arrange
            correct_login = "user"
            correct_session = 1
            init_balance = 100.0
            delta_correct_deposit = 100.0
            delta_correct_withdraw = 100.0

            #record
            deposit_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
            withdraw_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit - delta_correct_withdraw)
            self.data_source.deposit.return_value = deposit_response
            self.data_source.withdraw.return_value = withdraw_response

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:140:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f17fa40>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _________ TestServerlessAccountModuleData.test_withdraw_exceptions[2] __________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109ddea80>
    exception_code = 2

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR
        ])
        def test_withdraw_exceptions(self, exception_code):
            #arrange
            correct_login = "user"
            correct_session = 1
            init_balance = 50.0
            delta_correct_withdraw = 100.0

            #record
            self.data_source.withdraw.return_value = OperationResponse(exception_code, None)

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:172:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f1ab7a0>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _________ TestServerlessAccountModuleData.test_withdraw_exceptions[11] _________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109ddec60>
    exception_code = 11

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR
        ])
        def test_withdraw_exceptions(self, exception_code):
            #arrange
            correct_login = "user"
            correct_session = 1
            init_balance = 50.0
            delta_correct_withdraw = 100.0

            #record
            self.data_source.withdraw.return_value = OperationResponse(exception_code, None)

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:172:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f1ae720>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _________ TestServerlessAccountModuleData.test_withdraw_exceptions[5] __________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109dded20>
    exception_code = 5

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR
        ])
        def test_withdraw_exceptions(self, exception_code):
            #arrange
            correct_login = "user"
            correct_session = 1
            init_balance = 50.0
            delta_correct_withdraw = 100.0

            #record
            self.data_source.withdraw.return_value = OperationResponse(exception_code, None)

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:172:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f243c50>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    __________ TestServerlessAccountModuleData.test_get_balance_no_source __________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109ddeea0>

        def test_get_balance_no_source(self):
            #arrange
            correct_login = "user"
            correct_session = 1
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:194:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f1ad760>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ___________ TestServerlessAccountModuleData.test_get_balance_success ___________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109ddf050>

        def test_get_balance_success(self):
            #arrange
            correct_login = "user"
            correct_session = 1
            init_balance = 50.0

            #record
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, init_balance)

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:221:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f260a40>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ________ TestServerlessAccountModuleData.test_get_balance_exceptions[2] ________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109dde990>
    exception_code = 2

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR
        ])
        def test_get_balance_exceptions(self, exception_code):
            #arrange
            correct_login = "user"
            correct_session = 1
            init_balance = 50.0

            #record
            error_response = OperationResponse(exception_code, None)
            self.data_source.get_balance.return_value = error_response

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:252:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f20e330>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _______ TestServerlessAccountModuleData.test_get_balance_exceptions[11] ________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109dde450>
    exception_code = 11

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR
        ])
        def test_get_balance_exceptions(self, exception_code):
            #arrange
            correct_login = "user"
            correct_session = 1
            init_balance = 50.0

            #record
            error_response = OperationResponse(exception_code, None)
            self.data_source.get_balance.return_value = error_response

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:252:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f293d40>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ________ TestServerlessAccountModuleData.test_get_balance_exceptions[5] ________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109dddee0>
    exception_code = 5

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR
        ])
        def test_get_balance_exceptions(self, exception_code):
            #arrange
            correct_login = "user"
            correct_session = 1
            init_balance = 50.0

            #record
            error_response = OperationResponse(exception_code, None)
            self.data_source.get_balance.return_value = error_response

            #arrange_2
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:252:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f2602f0>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____________ TestServerlessAccountModuleData.test_account_get_login ____________

    self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109ddd6a0>

        def test_account_get_login(self):
            #arrange
            correct_login = "user"

            #act
    >       account = Account(correct_login)

    tests/ru/hse/client/TestServerlessAccountModuleData.py:269:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f2c62a0>, login = 'user'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____ TestServerlessClientIntegrationAuth.test_client_login_correct_success _____

    self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x109ddf8f0>

        def test_client_login_correct_success(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)

            #arrange_2
            client = Client(self.auth_source, self.data_source)

            #act
    >       account = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:33:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f2bbb00>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationAuth.test_client_logout_login_correct_success _

    self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x109ddff20>

        def test_client_logout_login_correct_success(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)


            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:79:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f386a20>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    __ TestServerlessClientIntegrationAuth.test_client_login_login_already_logged __

    self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x109e14110>

        def test_client_login_login_already_logged(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1

            #record
            self.auth_source.login.side_effect = [
                OperationResponse(OperationResponse.SUCCEED, session_id),
                OperationResponse(OperationResponse.ALREADY_LOGGED, None)
            ]

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:103:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f3d6540>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ___ TestServerlessClientIntegrationAuth.test_client_logout_not_logged_remote ___

    self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x109e142c0>

        def test_client_logout_not_logged_remote(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:127:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f39b590>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ___ TestServerlessClientIntegrationAuth.test_client_logout_not_logged_local ____

    self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x109e14470>

        def test_client_logout_not_logged_local(self):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            client = Client(self.auth_source, self.data_source)
    >       a = Account(correct_login)  # white box :(

    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:147:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f3934d0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____ TestServerlessClientIntegrationAuth.test_client_logout_logged_success _____

    self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x109e14620>

        def test_client_logout_logged_success(self):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:174:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f480770>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____ TestServerlessClientIntegrationAuth.test_client_logout_exceptions[11] _____

    self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x109e14830>
    exception_code = 11

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_client_logout_exceptions(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.auth_source.logout.return_value = OperationResponse(exception_code, None)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:199:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f4df170>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _____ TestServerlessClientIntegrationAuth.test_client_logout_exceptions[5] _____

    self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x109e149b0>
    exception_code = 5

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_client_logout_exceptions(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.auth_source.logout.return_value = OperationResponse(exception_code, None)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:199:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f446d20>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationAuth.test_client_double_logout_logged_success _

    self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x109e14b30>

        def test_client_double_logout_logged_success(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)
            session_id = 1

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.auth_source.logout.side_effect = [
                OperationResponse(OperationResponse.SUCCEED, None),
                OperationResponse(OperationResponse.NOT_LOGGED, None)
            ]

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       account = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:226:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f4c5af0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationData.test_client_get_balance_correct_success __

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e155b0>

        def test_client_get_balance_correct_success(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0

            #record (имитируем поведение)
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:32:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f52a5a0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationData.test_client_get_balance_local_not_logged_exceptions _

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109ddf860>

        def test_client_get_balance_local_not_logged_exceptions(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.NOT_LOGGED, start_balance)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:55:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f5ed8b0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    __ TestServerlessClientIntegrationData.test_client_get_balance_exceptions[2] ___

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e14aa0>
    exception_code = 2

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR
        ])
        def test_client_get_balance_exceptions(self, exception_code):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:88:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f5554f0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    __ TestServerlessClientIntegrationData.test_client_get_balance_exceptions[11] __

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e143b0>
    exception_code = 11

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR
        ])
        def test_client_get_balance_exceptions(self, exception_code):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:88:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f5ab860>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    __ TestServerlessClientIntegrationData.test_client_get_balance_exceptions[5] ___

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e140b0>
    exception_code = 5

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR
        ])
        def test_client_get_balance_exceptions(self, exception_code):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:88:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f5ac320>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ___ TestServerlessClientIntegrationData.test_client_deposit_correct_success ____

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e15760>

        def test_client_deposit_correct_success(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            delta_correct_deposit = 100.0

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:117:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f5865d0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationData.test_client_deposit_correct_get_balance_test_success _

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e15910>

        def test_client_deposit_correct_get_balance_test_success(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            delta_correct_deposit = 100.0

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:140:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f6deff0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationData.test_client_deposit_local_not_logged_exception _

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e15ac0>

        def test_client_deposit_local_not_logged_exception(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0
            delta_correct_deposit = 100.0

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
            self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:165:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f6744a0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationData.test_client_deposit_not_logged_exception_get_balance _

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e15c70>

        def test_client_deposit_not_logged_exception_get_balance(self):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0
            delta_correct_deposit = 100.0

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
            self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)

            # arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:198:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f6300b0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____ TestServerlessClientIntegrationData.test_client_deposit_exceptions[2] _____

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e15e80>
    exception_code = 2

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_client_deposit_exceptions(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            delta_correct_deposit = 100.0

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.deposit.return_value = OperationResponse(exception_code, None)

            # arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:233:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f6286b0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____ TestServerlessClientIntegrationData.test_client_deposit_exceptions[11] ____

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e16060>
    exception_code = 11

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_client_deposit_exceptions(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            delta_correct_deposit = 100.0

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.deposit.return_value = OperationResponse(exception_code, None)

            # arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:233:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f67d160>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____ TestServerlessClientIntegrationData.test_client_deposit_exceptions[5] _____

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e16120>
    exception_code = 5

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_client_deposit_exceptions(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            delta_correct_deposit = 100.0

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.deposit.return_value = OperationResponse(exception_code, None)

            # arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:233:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f6a3500>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationData.test_client_deposit_exceptions_get_balance[2] _

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e16300>
    exception_code = 2

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_client_deposit_exceptions_get_balance(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0
            delta_correct_deposit = 100.0

            # record
            self.auth_source.login.side_effect = [
                OperationResponse(OperationResponse.SUCCEED, session_id),
                OperationResponse(OperationResponse.SUCCEED, session_id)
            ]
            self.data_source.deposit.return_value = OperationResponse(exception_code, None)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)

            # arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:269:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f76c050>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationData.test_client_deposit_exceptions_get_balance[11] _

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e164e0>
    exception_code = 11

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_client_deposit_exceptions_get_balance(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0
            delta_correct_deposit = 100.0

            # record
            self.auth_source.login.side_effect = [
                OperationResponse(OperationResponse.SUCCEED, session_id),
                OperationResponse(OperationResponse.SUCCEED, session_id)
            ]
            self.data_source.deposit.return_value = OperationResponse(exception_code, None)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)

            # arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:269:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f785490>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationData.test_client_deposit_exceptions_get_balance[5] _

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e165a0>
    exception_code = 5

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_client_deposit_exceptions_get_balance(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0
            delta_correct_deposit = 100.0

            # record
            self.auth_source.login.side_effect = [
                OperationResponse(OperationResponse.SUCCEED, session_id),
                OperationResponse(OperationResponse.SUCCEED, session_id)
            ]
            self.data_source.deposit.return_value = OperationResponse(exception_code, None)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)

            # arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:269:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f78e0f0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    __________ TestServerlessClientIntegrationData.test_withdraw_no_money __________

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e16720>

        def test_withdraw_no_money(self):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            session_id = 1
            more_balance_withdraw = 100.0
            initial_balance = 50.0

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY,
                                                                         initial_balance)  # Предполагаем метод "withdrawal" вместо "withdraw"

            # arrange_2
            client = Client(self.auth_source, self.data_source)
    >       account = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:298:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f762600>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _________ TestServerlessClientIntegrationData.test_withdraw_successful _________

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e168d0>

        def test_withdraw_successful(self):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            session_id = 1
            deposit_amount = 500.0
            withdraw_amount = 200.0

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, deposit_amount)
            self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
                                                                       deposit_amount - withdraw_amount)

            # arrange_2
            client = Client(self.auth_source, self.data_source)
    >       account = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:326:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f767020>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    __ TestServerlessClientIntegrationData.test_withdraw_correct_balance_success ___

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e16a80>

        def test_withdraw_correct_balance_success(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(
                correct_password)  # Замените на актуальную реализацию получения хеша пароля
            session_id = 1
            start_balance = 0.0
            delta_withdraw = 100.0
            delta_deposit = 100.0

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_deposit)
            self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
                                                                       delta_deposit - delta_withdraw)
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED,
                                                                         delta_deposit - delta_withdraw)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       account = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:356:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f8ac4d0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____ TestServerlessClientIntegrationData.test_withdraw_not_logged_exception ____

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e16c30>

        def test_withdraw_not_logged_exception(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            delta_withdraw = 100.0

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
            self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       account = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:382:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f8b0f50>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ___ TestServerlessClientIntegrationData.test_withdraw_not_logged_get_balance ___

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e16de0>

        def test_withdraw_not_logged_get_balance(self):
            #arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0
            delta_withdraw = 100.0

            #record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
            self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)

            #arrange_2
            client = Client(self.auth_source, self.data_source)
    >       account = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:414:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f8f06b0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____ TestServerlessClientIntegrationData.test_client_withdraw_exceptions[2] ____

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e17020>
    exception_code = 2

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_client_withdraw_exceptions(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0
            delta_correct_withdraw = 100.0

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.withdraw.return_value = OperationResponse(exception_code, None)

            # arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:448:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f8f8290>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ___ TestServerlessClientIntegrationData.test_client_withdraw_exceptions[11] ____

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e17200>
    exception_code = 11

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_client_withdraw_exceptions(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0
            delta_correct_withdraw = 100.0

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.withdraw.return_value = OperationResponse(exception_code, None)

            # arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:448:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f87b170>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    ____ TestServerlessClientIntegrationData.test_client_withdraw_exceptions[5] ____

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e172c0>
    exception_code = 5

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ])
        def test_client_withdraw_exceptions(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0
            delta_correct_withdraw = 100.0

            # record
            self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.withdraw.return_value = OperationResponse(exception_code, None)

            # arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:448:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f8bfbf0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationData.test_client_withdraw_exceptions_get_balance[2] _

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e174d0>
    exception_code = 2

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR
        ])
        def test_client_withdraw_exceptions_get_balance(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0
            delta_correct_withdraw = 100.0

            # record
            self.auth_source.login.side_effect = [
                OperationResponse(OperationResponse.SUCCEED, session_id),
                OperationResponse(OperationResponse.SUCCEED, session_id)
            ]
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)

            # Arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:487:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f8aa060>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationData.test_client_withdraw_exceptions_get_balance[11] _

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e176e0>
    exception_code = 11

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR
        ])
        def test_client_withdraw_exceptions_get_balance(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0
            delta_correct_withdraw = 100.0

            # record
            self.auth_source.login.side_effect = [
                OperationResponse(OperationResponse.SUCCEED, session_id),
                OperationResponse(OperationResponse.SUCCEED, session_id)
            ]
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)

            # Arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:487:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f9c6ba0>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    _ TestServerlessClientIntegrationData.test_client_withdraw_exceptions_get_balance[5] _

    self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109e16ed0>
    exception_code = 5

        @pytest.mark.parametrize("exception_code", [
            OperationResponse.NOT_LOGGED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR
        ])
        def test_client_withdraw_exceptions_get_balance(self, exception_code):
            # arrange
            correct_login = "someLogin"
            correct_password = "somePassword"
            encoded_password = AccountManager.get_encoded_password(correct_password)
            session_id = 1
            start_balance = 0.0
            delta_correct_withdraw = 100.0

            # record
            self.auth_source.login.side_effect = [
                OperationResponse(OperationResponse.SUCCEED, session_id),
                OperationResponse(OperationResponse.SUCCEED, session_id)
            ]
            self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
            self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
            self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)

            # Arrange_2
            client = Client(self.auth_source, self.data_source)
    >       a = client.login(correct_login, correct_password)

    tests/ru/hse/client/TestServerlessClientIntegrationData.py:487:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    src/ru/hse/client/Client.py:38: in login
        account = self.account_manager.login(login, password)
    src/ru/hse/client/AccountManager.py:80: in login
        response = self.call_login(login, hashed)
    src/ru/hse/client/AccountManager.py:123: in call_login
        account = Account(login)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <ru.hse.Account.Account object at 0x10f9ff230>, login = 'someLogin'

        def __init__(self, login):
            self.storage: "Optional[IAccountDataSource]" = None
            self.login = login
            self._private_key = [None] * 256
            self.active_session = None

    >       r = random.Random(hash(login))
    E       NameError: name 'random' is not defined. Did you forget to import 'random'

    src/ru/hse/Account.py:15: NameError
    =========================== short test summary info ============================
    FAILED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success
    FAILED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_login_success
    FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_success
    FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_already_logged_local
    FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_success
    FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_remote
    FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_local
    FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_incorrect_session
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_no_source
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_success
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[2]
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[11]
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[5]
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_source
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_money
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_success
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[2]
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[11]
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[5]
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_no_source
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_success
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[2]
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[11]
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[5]
    FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_account_get_login
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_correct_success
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_login_correct_success
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_login_already_logged
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_remote
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_local
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_logged_success
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[11]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[5]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_double_logout_logged_success
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_correct_success
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_local_not_logged_exceptions
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[2]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[11]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[5]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_success
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_get_balance_test_success
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_local_not_logged_exception
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_not_logged_exception_get_balance
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[2]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[11]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[5]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[2]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[11]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[5]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_no_money
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_successful
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_correct_balance_success
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_exception
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_get_balance
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[2]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[11]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[5]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[2]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[11]
    FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[5]
    60 failed, 11 passed in 5.69s

Код завершения: **1**.

## Итог

Обнаружены ошибки.
