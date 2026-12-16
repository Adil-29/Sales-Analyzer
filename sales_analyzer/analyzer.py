"""SalesAnalyzer: reporting on a long-format sales DataFrame."""
from __future__ import annotations

import pandas as pd

### Answers business questions about a DataFrame with the columns
class SalesAnalyzer:
    """Answers business questions about a DataFrame with the columns
    ``date, product, category, quantity, revenue``."""

    def __init__(self, df: pd.DataFrame) -> None:
        required = {"date", "product", "category", "quantity", "revenue"}
        missing = required - set(df.columns)
        if missing:
            raise ValueError(f"missing columns: {sorted(missing)}")
        self.df = df.copy()
        self.df["date"] = pd.to_datetime(self.df["date"])

    def top_n_products(self, n: int = 5) -> pd.DataFrame:
        """Top ``n`` products by total revenue (groupby)."""
        return (
            self.df.groupby("product")[["quantity", "revenue"]]
            .sum()
            .nlargest(n, "revenue")
        )

    def revenue_by_category(self) -> pd.DataFrame:
        """Total revenue and units per category (pivot_table)."""
        return self.df.pivot_table(
            index="category", values=["quantity", "revenue"], aggfunc="sum"
        ).sort_values("revenue", ascending=False)

    def category_by_month(self) -> pd.DataFrame:
        """Revenue with categories as rows and months as columns (pivot_table)."""
        month = self.df["date"].dt.to_period("M").astype(str)
        return self.df.pivot_table(
            index="category", columns=month, values="revenue", aggfunc="sum"
        )

    def monthly_summary(self) -> pd.DataFrame:
        """Revenue, units and best daily revenue per calendar month (resample)."""
        daily = self.df.set_index("date").resample("D")[["quantity", "revenue"]].sum()
        monthly = daily.resample("MS").agg(
            revenue=("revenue", "sum"),
            quantity=("quantity", "sum"),
            best_day_revenue=("revenue", "max"),
        )
        monthly.index = monthly.index.strftime("%Y-%m")
        monthly.index.name = "month"
        return monthly

    def best_day(self) -> tuple[pd.Timestamp, float]:
        """Date with the highest total revenue and that revenue (groupby)."""
        totals = self.df.groupby("date")["revenue"].sum()
        return totals.idxmax(), float(totals.max())