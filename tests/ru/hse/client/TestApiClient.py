from unittest.mock import patch

import requests

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient


def test_withdraw_returns_server_response():
    client = ApiClient("https://example.test")
    with patch("requests.post", autospec=True) as post:
        post.return_value.text = "0|1|accepted"
        result = client.withdraw("account", 12, 1.5)

    assert result.code == OperationResponse.SUCCEED
    assert result.body == "accepted"
    post.assert_called_once_with(
        "https://example.test/account/withdraw",
        json={"login": "account", "session": 12, "amount": 1.5},
        timeout=10,
    )
    post.return_value.raise_for_status.assert_called_once_with()


def test_deposit_timeout_is_connection_error():
    client = ApiClient("https://example.test")
    with patch("requests.post", autospec=True, side_effect=requests.Timeout):
        result = client.deposit("account", 12, 1.5)

    assert result.code == OperationResponse.CONNECTION_ERROR


def test_response_body_can_contain_delimiters():
    response = OperationResponse.from_string("0|1|part one|part two")

    assert response.code == OperationResponse.SUCCEED
    assert response.body == "part one|part two"
    assert str(response) == "SUCCEED[part one|part two]"
    assert response.to_result_string() == "0|1|part one|part two"
