import pytest
from omnicart_pipeline.pipeline.api_client import APIClient


@pytest.fixture
def mock_response(monkeypatch):
    """Mock requests.get to simulate pagination for products."""
    class MockResponse:
        def __init__(self, data):
            self._data = data
            self.status_code = 200

        def json(self):
            return self._data

        def raise_for_status(self):
            pass

    def mock_get(url, params=None, timeout=5):
        # First page returns data, second page returns empty list
        if params and params.get("page") == 1:
            return MockResponse([{"id": 1, "title": "Product 1"}])
        return MockResponse([])

    # Replace the original requests.get with our fake one
    monkeypatch.setattr("requests.get", mock_get)
    return mock_get


def test_get_all_products_pagination(mock_response):
    """Test that pagination stops correctly and combines results."""
    client = APIClient("https://fakeapi.com", limit=5)
    products = client.get_all_products()

    assert len(products) == 1
    assert products[0]["title"] == "Product 1"


@pytest.fixture
def mock_users(monkeypatch):
    """Mock requests.get to simulate user API call."""
    class MockResponse:
        def __init__(self, data):
            self._data = data
            self.status_code = 200

        def json(self):
            return self._data

        def raise_for_status(self):
            pass

    def mock_get(url, params=None, timeout=5):
        if "users" in url:
            return MockResponse([{"id": 1, "username": "seller1"}])
        return MockResponse([])

    monkeypatch.setattr("requests.get", mock_get)
    return mock_get


def test_get_all_users(mock_users):
    """Test fetching all users."""
    client = APIClient("https://fakeapi.com")
    users = client.get_all_users()

    assert isinstance(users, list)
    assert users[0]["username"] == "seller1"
