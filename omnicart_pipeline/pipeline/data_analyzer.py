import pandas as pd

class DataAnalyzer:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def analyze(self):
        # Handle empty or invalid data safely
        if self.df is None or self.df.empty or "username" not in self.df.columns:
            return {}

        # Ensure required columns exist
        df = self.df.copy()
        for col in ["revenue", "price", "title"]:
            if col not in df.columns:
                df[col] = 0 if col in ["revenue", "price"] else ""

        grouped = df.groupby("username", dropna=False).agg(
            total_revenue=pd.NamedAgg(column="revenue", aggfunc="sum"),
            total_products=pd.NamedAgg(column="title", aggfunc="count"),
            avg_price=pd.NamedAgg(column="price", aggfunc="mean"),
        )

        result = grouped.to_dict(orient="index")
        return result
