"""Имена, использование которых Vulture не видит в коде проекта."""

from unittest.mock import Mock

from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client

# Точка доступа к менеджеру для тестов.
Client.get_account_manager

# ApiClient реализует метод ping из IAuthorizationSource для вызывающего кода.
ApiClient.ping

# Публичное строковое представление ответа при обработке исключения.
# OperationResponse.to_result_string вызывается из OperationException.
OperationException.to_result_string

# Моки читают side_effect при вызове и возвращают ответы из списка.
Mock.side_effect

# Именованные экземпляры ответов соответствуют публичным константам из JAR.
# Остальные экземпляры используются напрямую в src, для них исключений нет.
OperationResponse.ACCOUNT_MANAGER_RESPONSE
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE
OperationResponse.UNDEFINED_ERROR_RESPONSE
OperationResponse.SUCCEED_RESPONSE
OperationResponse.NO_MONEY_RESPONSE
OperationResponse.ENCODING_ERROR_RESPONSE
OperationResponse.ALREADY_INITIATED_RESPONSE
OperationResponse.NULL_ARGUMENT_EXCEPTION
