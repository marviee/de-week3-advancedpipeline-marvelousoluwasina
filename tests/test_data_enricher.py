import pandas as pd
from omnicart_pipeline.pipeline.data_enricher import DataEnricher


def test_enrich_successful_merge():
    products = [
        {"id": 1, "title": "Bag", "price": 50, "userId": 101, "rating": {"rate": 4.5, "count": 2}},
        {"id": 2, "title": "Shoes", "price": 80, "userId": 102, "rating": {"rate": 4.0, "count": 1}},
    ]
    users = [
        {"id": 101, "username": "sellerA", "email": "a@example.com"},
        {"id": 102, "username": "sellerB", "email": "b@example.com"},
    ]

    enricher = DataEnricher(products, users)
    enriched_df = enricher.enrich()

    assert "revenue" in enriched_df.columns
    assert enriched_df.loc[0, "revenue"] == 100  # 50 * 2
    assert enriched_df.loc[1, "username"] == "sellerB"


def test_missing_user_handled_gracefully():
    products = [{"id": 1, "title": "Book", "price": 20, "userId": 999, "rating": {"count": 5}}]
    users = [{"id": 101, "username": "sellerA"}]

    enricher = DataEnricher(products, users)
    enriched_df = enricher.enrich()

    assert enriched_df.loc[0, "username"] == "Unknown"
    assert enriched_df.loc[0, "revenue"] == 100  # 20 * 5


def test_invalid_price_is_coerced():
    products = [{"id": 1, "title": "Toy", "price": "abc", "userId": 101, "rating": {"count": 3}}]
    users = [{"id": 101, "username": "sellerA"}]

    enricher = DataEnricher(products, users)
    enriched_df = enricher.enrich()

    assert enriched_df.loc[0, "revenue"] == 0
