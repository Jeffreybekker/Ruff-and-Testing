import pytest
import requests

from order_sender import send_order_to_api


@pytest.fixture
def sample_order():
    return {
        "product_id": 123,
        "quantity": 2,
        "price": 19.99,
    }


def test_send_order_success(monkeypatch, sample_order):
    def fake_post(url, json):
        class FakeResponse:
            def raise_for_status(self):
                pass

            def json(self):
                return {"status": "ok", "order_id": 456}

        return FakeResponse()

    monkeypatch.setattr("order_sender.requests.post", fake_post)

    result = send_order_to_api(sample_order)
    assert result["status"] == "ok"
    assert "order_id" in result


def test_send_order_failure(monkeypatch, sample_order):
    def fake_post(url, json):
        class FakeResponse:
            def raise_for_status(self):
                raise requests.HTTPError("500 Server Error")

        return FakeResponse()

    monkeypatch.setattr("order_sender.requests.post", fake_post)

    result = send_order_to_api(sample_order)
    assert result["status"] == "error"
    assert "Server Error" in result["message"]
