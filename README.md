OmniCart Analytics – Multi-Source Data Enrichment Pipeline

This project is part of Week 4’s assignment — building a multi-source data enrichment pipeline that connects to external APIs, handles pagination, merges datasets, and generates a seller performance report.

The idea is simple:
We pull product and seller data from the FakeStore API
, clean and join them together, then calculate metrics like total revenue and number of products sold per seller.

🚀 Pipeline Overview

The project follows a modular structure — each part of the pipeline handles one clear responsibility:

Module	Description
config.py	Loads configuration (like API base URL & pagination limit) from pipeline.cfg.
api_client.py	Handles API calls for products and users. Supports pagination and error handling.
data_enricher.py	Combines both datasets using pandas, calculates revenue, and cleans missing values.
data_analyzer.py	Groups data by seller to compute total revenue, number of products, and average price.
pipeline.py	Ties everything together — runs all steps and exports a final JSON report.
⚙️ Pagination Strategy

The APIClient makes repeated requests using a limit parameter until the API returns an empty list, meaning no more pages.
This ensures that even if there are hundreds of products, the pipeline still collects them all without missing data.

🧠 Data Enrichment Logic

Each product is linked to its seller (from /users) using the userId field.
We then calculate a revenue column as:

revenue = price * rating.count


Finally, the analyzer aggregates data to find top sellers and average product prices.

🧪 Testing

pytest was used for all tests.

Tests cover each component: configuration, pagination, enrichment, and the full pipeline integration.

API calls were mocked using unittest.mock to avoid real HTTP requests.

Run tests with:

pytest -v

📁 Folder Structure
omnicart_pipeline/
│
├── pipeline/
│   ├── __init__.py
│   ├── config.py
│   ├── api_client.py
│   ├── data_enricher.py
│   ├── data_analyzer.py
│   └── pipeline.py
│
├── tests/
│   ├── __init__.py
│   ├── test_api_client.py
│   ├── test_config.py
│   ├── test_data_enricher.py
│   ├── test_data_analyzer.py
│   └── test_pipeline_integration.py
│
├── main.py
├── pipeline.cfg
├── requirements.txt
└── README.md


👨🏽‍💻 Author

Marvelous Oluwasina
Data Engineering Enthusiast | Week 4 Advanced Pipeline Project