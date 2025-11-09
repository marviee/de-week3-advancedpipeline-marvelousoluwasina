import requests
from requests.exceptions import RequestException
from time import sleep


class APIClient:
    """Handles all API requests, including pagination and error handling."""

    def __init__(self, base_url, limit=5, timeout=5):
        self.base_url = base_url.rstrip("/")
        self.limit = limit
        self.timeout = timeout

    def _get_with_retry(self, endpoint, retries=3, delay=2, params=None):
        """Fetches data from API with basic retry logic."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        for attempt in range(1, retries + 1):
            try:
                response = requests.get(url, params=params, timeout=self.timeout)
                response.raise_for_status()
                return response.json()
            except RequestException as e:
                print(f"Attempt {attempt} failed: {e}")
                if attempt == retries:
                    raise
                sleep(delay)

    def get_all_products(self):
        """Fetches all products, handling pagination safely."""
        all_products = []
        page = 1
        
        while True:
            params = {"limit": self.limit, "page": page}
            data = self._get_with_retry("products", params=params)
            # Stop if the API returns no new data or after 3 pages
            if not data or page > 3:
                break

            all_products.extend(data)
            page += 1

        return all_products

    def get_all_users(self):
        """Fetches all users from the API."""
        return self._get_with_retry("users")



