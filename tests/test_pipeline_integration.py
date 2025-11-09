import json
import pytest
from unittest.mock import patch, MagicMock
from omnicart_pipeline.pipeline.pipeline import Pipeline


@pytest.fixture
def mock_data():
    """Provide sample product and user data for the pipeline."""
    products = [
        {"id": 1, "title": "Laptop", "price": 1500, "userId": 1, "rating": {"count": 3}},
        {"id": 2, "title": "Phone", "price": 800, "userId": 2, "rating": {"count": 5}},
    ]
    users = [
        {"id": 1, "username": "Alice", "email": "alice@example.com", "name": {"firstname": "Alice", "lastname": "A"}},
        {"id": 2, "username": "Bob", "email": "bob@example.com", "name": {"firstname": "Bob", "lastname": "B"}},
    ]
    return products, users


@patch("omnicart_pipeline.pipeline.pipeline.APIClient")
def test_pipeline_run_success(mock_api_client_class, mock_data, tmp_path):
    """Test that the pipeline runs successfully and generates an output file."""
    mock_api_client = MagicMock()
    mock_api_client.get_all_products.return_value = mock_data[0]
    mock_api_client.get_all_users.return_value = mock_data[1]

    # Mock the APIClient class itself to return our fake client
    mock_api_client_class.return_value = mock_api_client

    # Temporary config file path
    config_file = tmp_path / "pipeline.cfg"
    config_file.write_text("[api]\nbase_url=https://fakestoreapi.com/\nlimit=5")

    pipeline = Pipeline(config_path=str(config_file))
    output_path = pipeline.run()

    # Check that output file exists and has valid JSON
    with open(output_path, "r") as f:
        data = json.load(f)

    assert isinstance(data, dict)
    assert "Alice" in str(data) or "Bob" in str(data)
    assert output_path.endswith("seller_performance_report.json")


@patch("omnicart_pipeline.pipeline.pipeline.APIClient")
def test_pipeline_empty_data(mock_api_client_class, tmp_path):
    """Test pipeline handles empty datasets gracefully."""
    mock_api_client = MagicMock()
    mock_api_client.get_all_products.return_value = []
    mock_api_client.get_all_users.return_value = []
    mock_api_client_class.return_value = mock_api_client

    config_file = tmp_path / "pipeline.cfg"
    config_file.write_text("[api]\nbase_url=https://fakestoreapi.com/\nlimit=5")

    pipeline = Pipeline(config_path=str(config_file))
    output_path = pipeline.run()

    with open(output_path, "r") as f:
        data = json.load(f)

    # The report should be empty or contain no sellers
    assert isinstance(data, dict)
    assert len(data) == 0
