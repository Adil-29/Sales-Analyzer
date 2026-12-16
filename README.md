# Sales_Analyzer
# Sales Analyzer

A small Python project that simulates 90 days of store sales with **NumPy**,
loads the data into **pandas**, saves it to CSV and prints a sales report.

## Project layout

```
sales-analyzer/
├── main.py                    # runs the whole pipeline and prints the report
├── requirements.txt
├── sales_analyzer/
│   ├── models.py              # Product, PerishableProduct, Store
│   ├── simulation.py          # NumPy simulation + vectorized metrics
│   ├── data_io.py             # DataFrame builder, CSV save/load
│   └── analyzer.py            # SalesAnalyzer (groupby, resample, pivot_table)
└── output/sales.csv           # generated on run (git-ignored)
```

## What each class does

### `Product` (`models.py`)
A single item with `name`, `category`, `price` and `cost`.
- `margin` (property): profit per unit, `price - cost`.
- `__repr__`: readable representation, e.g. `Product(name='Notebook', ...)`.

### `PerishableProduct(Product)`
A product that spoils quickly and is sold at a discount. It takes an extra
`discount` (default 20%) and **overrides `price`** to return
`list price * (1 - discount)`, so `margin` automatically uses the discounted price.

### `Store`
Holds a list of products. Supports `add_product()`, `len()`, iteration, and the
column accessors `names`, `categories`, `prices` and `costs`.

### `simulation.py` (functions)
- `simulate_quantities()` uses `np.random.default_rng(42)` to create a 2-D array
  of units sold, shape `(products, 90 days)`.
- `compute_metrics()` returns a `SalesMetrics` object with revenue
  (`quantities * prices[:, None]`), daily totals, the best day and the
  best-selling product. Everything is vectorized: no Python loops.

### `SalesAnalyzer` (`analyzer.py`)
Takes a DataFrame with columns `date, product, category, quantity, revenue`.
- `top_n_products(n)`: `groupby` on product, top N by revenue.
- `revenue_by_category()`: `pivot_table` of revenue and units per category.
- `category_by_month()`: `pivot_table` with categories as rows, months as columns.
- `monthly_summary()`: `resample` to monthly revenue, units and best day.
- `best_day()`: `groupby` on date, returns the highest-revenue day.

## How to run

```bash
git clone <your-repo-url>
cd sales-analyzer
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

The run writes `output/sales.csv`, reads it back and prints the report.
Because the RNG seed is fixed (42), the output is identical every time.

## Git workflow

Each feature was built on its own branch (`chore/repo-setup`, `feature/models`,
`feature/numpy-simulation`, `feature/pandas-io`, `feature/sales-analyzer`,
`feature/main-report`, `docs/readme`) and merged into `main` via pull request.
The first release is tagged `v1.0`.