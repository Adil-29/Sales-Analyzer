"""Turn the simulated NumPy arrays into a pandas DataFrame and persist it as CSV."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from .models import Store

COLUMNS = ["date", "product", "category", "quantity", "revenue"]

## Flattening (products, days) arrays into a long-format DataFrame.
def build_dataframe(
    store: Store, quantities: np.ndarray, revenue: np.ndarray, start: str = "2026-01-01"
) -> pd.DataFrame:
    """Flatten (products, days) arrays into a long-format DataFrame."""
    n_products, n_days = quantities.shape
    dates = pd.date_range(start, periods=n_days, freq="D")
    return pd.DataFrame(
        {
            "date": np.tile(dates, n_products),
            "product": np.repeat(store.names, n_days),
            "category": np.repeat(store.categories, n_days),
            "quantity": quantities.ravel(),
            "revenue": revenue.ravel().round(2),
        },
        columns=COLUMNS,
    )
## Persisting the DataFrame as CSV.

def save_csv(df: pd.DataFrame, path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    return path


def load_csv(path: str | Path) -> pd.DataFrame:
    return pd.read_csv(path, parse_dates=["date"])