import json
from .config import ConfigManager
from .api_client import APIClient
from .data_enricher import DataEnricher
from .data_analyzer import DataAnalyzer


class Pipeline:
    """Runs the full OmniCart data enrichment pipeline."""

    def __init__(self, config_path="pipeline.cfg"):
        self.config_path = config_path

    def run(self):
        """Executes all pipeline stages and returns final report path."""
        print("🔧 Loading configuration...")
        config = ConfigManager(self.config_path)

        print("Initializing API client...")
        client = APIClient(config.get("api", "base_url"))

        print("Fetching products (with pagination)...")
        products = client.get_all_products(limit=config.getint("api", "limit"))

        print("Fetching user data...")
        users = client.get_all_users()

        print("Enriching data...")
        enricher = DataEnricher(products, users)
        enriched_df = enricher.enrich()

        print(" Analyzing seller performance...")
        analyzer = DataAnalyzer(enriched_df)
        report = analyzer.analyze()

        output_file = "seller_performance_report.json"
        print(f" Saving report to {output_file}...")
        with open(output_file, "w") as f:
            json.dump(report, f, indent=4)

        print(" Pipeline completed successfully!")
        return output_file


if __name__ == "__main__":
    pipeline = Pipeline()
    pipeline.run()
