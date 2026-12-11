"""Имена, которые Vulture помечает как неиспользуемые, но удалять их нельзя."""

from unittest.mock import Mock

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client

# Публичный метод доступа к AccountManager из исходного API (помечен для тестов).
Client.get_account_manager

# Реализация метода ping из интерфейса IAuthorizationSource.
ApiClient.ping

# Тесты присваивают эти атрибуты мокам, а читает их сам unittest.mock при вызове.
Mock.return_value
Mock.side_effect

# Предопределённые ответы из исходного OperationResponse (константы JAR).
# Остальные три (NOT_LOGGED, INCORRECT_SESSION, CONNECTION_ERROR) используются в src.
OperationResponse.ACCOUNT_MANAGER_RESPONSE
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE
OperationResponse.UNDEFINED_ERROR_RESPONSE
OperationResponse.SUCCEED_RESPONSE
OperationResponse.NO_MONEY_RESPONSE
OperationResponse.ENCODING_ERROR_RESPONSE
OperationResponse.ALREADY_INITIATED_RESPONSE
OperationResponse.NULL_ARGUMENT_EXCEPTION
