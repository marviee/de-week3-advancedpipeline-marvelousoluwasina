import pandas as pd

class DataEnricher:
    def __init__(self, products, users):
        self.products = products
        self.users = users

    def enrich(self):
        if not self.products or not self.users:
            # Return an empty DataFrame safely
            return pd.DataFrame()

        product_df = pd.DataFrame(self.products)
        user_df = pd.DataFrame(self.users)

        # Convert to numeric where needed
        product_df["price"] = pd.to_numeric(product_df["price"], errors="coerce").fillna(0)
        product_df["quantity"] = product_df["rating"].apply(lambda r: r.get("count", 0) if isinstance(r, dict) else 0)

        merged = pd.merge(
            product_df,
            user_df,
            how="left",
            left_on="userId",
            right_on="id",
            suffixes=("_product", "_user"),
        )

        # Calculate revenue
        merged["revenue"] = merged["price"] * merged["quantity"]

        # Fill missing fields safely (some users may not exist)
        for col in ["username", "email"]:
            if col not in merged.columns:
                merged[col] = "Unknown"
            else:
                merged[col] = merged[col].fillna("Unknown")

        return merged
