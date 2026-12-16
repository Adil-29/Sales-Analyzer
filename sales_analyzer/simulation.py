"""Vectorized NumPy simulation and metrics (no Python loops)."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

## Generating random sales data with NumPy is much faster than using Python loops.
def simulate_quantities(n_products: int, n_days: int = 90, seed: int = 42) -> np.ndarray:
    """Simulate units sold as a 2-D array of shape (n_products, n_days).

    Each product gets its own average daily demand; daily units are Poisson
    distributed around it.
    """
    rng = np.random.default_rng(seed)
    mean_daily = rng.uniform(5, 40, size=(n_products, 1))
    return rng.poisson(mean_daily, size=(n_products, n_days))
## Generating random sales data.

@dataclass(frozen=True)
class SalesMetrics:
    revenue: np.ndarray          # (products, days)
    daily_totals: np.ndarray     # (days,)
    product_revenue: np.ndarray  # (products,)
    product_units: np.ndarray    # (products,)
    best_day_index: int          # day with the highest total revenue
    best_product_index: int      # product with the most units sold

## Computing sales metrics.
def compute_metrics(prices, quantities: np.ndarray) -> SalesMetrics:
    """Compute revenue, daily totals, best day and best seller via broadcasting."""
    prices = np.asarray(prices, dtype=float)
    revenue = quantities * prices[:, None]
    daily_totals = revenue.sum(axis=0)
    product_units = quantities.sum(axis=1)
    return SalesMetrics(
        revenue=revenue,
        daily_totals=daily_totals,
        product_revenue=revenue.sum(axis=1),
        product_units=product_units,
        best_day_index=int(daily_totals.argmax()),
        best_product_index=int(product_units.argmax()),
    )