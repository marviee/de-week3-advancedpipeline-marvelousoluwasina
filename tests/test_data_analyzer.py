import pandas as pd
from omnicart_pipeline.pipeline.data_analyzer import DataAnalyzer


def test_analyze_returns_correct_metrics():
    data = {
        "username": ["sellerA", "sellerA", "sellerB"],
        "price": [100, 200, 50],
        "revenue": [300, 400, 100],
        "id_product": [1, 2, 3],
    }
    df = pd.DataFrame(data)

    analyzer = DataAnalyzer(df)
    result = analyzer.analyze()

    # sellerA → revenue = 700 (300 + 400), avg price = 150, total products = 2
    assert "sellerA" in result
    assert result["sellerA"]["total_revenue"] == 700
    assert result["sellerA"]["avg_price"] == 150
    assert result["sellerA"]["total_products"] == 2

    # sellerB
    assert result["sellerB"]["total_revenue"] == 100
    assert result["sellerB"]["total_products"] == 1


def test_analyze_handles_missing_usernames():
    data = {
        "username": ["Unknown", "sellerA"],
        "price": [100, 200],
        "revenue": [300, 400],
        "id_product": [1, 2],
    }
    df = pd.DataFrame(data)

    analyzer = DataAnalyzer(df)
    result = analyzer.analyze()

    assert "Unknown" in result
    assert result["Unknown"]["total_revenue"] == 300
