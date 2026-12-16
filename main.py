"""Run the full pipeline: simulate -> DataFrame -> CSV -> analyze -> print report."""
from __future__ import annotations

import pandas as pd

from sales_analyzer.analyzer import SalesAnalyzer
from sales_analyzer.data_io import build_dataframe, load_csv, save_csv
from sales_analyzer.models import PerishableProduct, Product, Store
from sales_analyzer.simulation import compute_metrics, simulate_quantities

CSV_PATH = "output/sales.csv"
N_DAYS = 90


def build_store() -> Store:
    return Store(
        "Corner Market",
        [
            Product("Laptop Stand", "Electronics", 45.00, 28.00),
            Product("USB-C Cable", "Electronics", 12.00, 4.50),
            Product("Notebook", "Stationery", 5.50, 2.00),
            Product("Gel Pens (10)", "Stationery", 8.00, 3.00),
            Product("Water Bottle", "Home", 18.00, 9.00),
            Product("Desk Lamp", "Home", 32.00, 18.00),
            PerishableProduct("Sandwich", "Food", 7.00, 3.50, discount=0.15),
            PerishableProduct("Fresh Juice", "Food", 6.00, 2.50, discount=0.25),
        ],
    )


def main() -> None:
    pd.options.display.float_format = "{:,.2f}".format
    store = build_store()

    quantities = simulate_quantities(len(store), n_days=N_DAYS, seed=42)
    metrics = compute_metrics(store.prices, quantities)

    df = build_dataframe(store, quantities, metrics.revenue)
    save_csv(df, CSV_PATH)### save the DataFrame as CSV
    analyzer = SalesAnalyzer(load_csv(CSV_PATH))  # read back from disk

    print(f"=== Sales report: {store.name} ({len(store)} products, {N_DAYS} days) ===\n")

    print("NumPy summary")
    print(f"  Total revenue : {metrics.daily_totals.sum():,.2f}")
    print(f"  Best-selling  : {store.names[metrics.best_product_index]} "
          f"({metrics.product_units[metrics.best_product_index]:,} units)")
    print(f"  Best day (idx): day {metrics.best_day_index + 1} "
          f"({metrics.daily_totals[metrics.best_day_index]:,.2f})\n")

    print("Top 5 products by revenue")
    print(analyzer.top_n_products(5), "\n")

    print("Revenue by category")
    print(analyzer.revenue_by_category(), "\n")

    print("Revenue by category and month")
    print(analyzer.category_by_month(), "\n")

    print("Monthly summary")
    print(analyzer.monthly_summary(), "\n")

    day, revenue = analyzer.best_day()
    print(f"Best day: {day:%A, %d %B %Y} with revenue {revenue:,.2f}")


if __name__ == "__main__":
    main()