"""Domain models: Product, PerishableProduct and Store."""
from __future__ import annotations

from operator import attrgetter
from typing import Iterable, Iterator

## create simple domain model for a store with products and categories
class Product:
    """A product sold in the store."""

    def __init__(self, name: str, category: str, price: float, cost: float) -> None:
        if price < 0 or cost < 0:
            raise ValueError("price and cost must be non-negative")
        self.name = name
        self.category = category
        self._price = float(price)
        self.cost = float(cost)

    @property
    def price(self) -> float:
        """Selling price per unit."""
        return self._price

    @property
    def margin(self) -> float:
        """Profit per unit: selling price minus cost."""
        return self.price - self.cost

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(name={self.name!r}, category={self.category!r}, "
            f"price={self.price:.2f}, cost={self.cost:.2f})"
        )

## A product that is sold at a discount because it spoils quickly.
class PerishableProduct(Product):
    """A product that is sold at a discount because it spoils quickly.

    The ``price`` property is overridden so it returns the list price minus
    the discount; ``margin`` therefore reflects the discounted price.
    """

    def __init__(
        self, name: str, category: str, price: float, cost: float, discount: float = 0.2
    ) -> None:
        if not 0 <= discount < 1:
            raise ValueError("discount must be in [0, 1)")
        super().__init__(name, category, price, cost)
        self.discount = discount

    @property
    def price(self) -> float:
        return self._price * (1 - self.discount)

    def __repr__(self) -> str:
        return super().__repr__()[:-1] + f", discount={self.discount:.0%})"

## A store holding a list of products.
class Store:
    """A store holding a list of products."""

    def __init__(self, name: str, products: Iterable[Product] | None = None) -> None:
        self.name = name
        self.products: list[Product] = list(products or [])

    def add_product(self, product: Product) -> None:
        self.products.append(product)

    def __len__(self) -> int:
        return len(self.products)

    def __iter__(self) -> Iterator[Product]:
        return iter(self.products)

    def __repr__(self) -> str:
        return f"Store(name={self.name!r}, products={len(self)})"

    def _column(self, attr: str) -> list:
        return list(map(attrgetter(attr), self.products))

    @property
    def names(self) -> list[str]:
        return self._column("name")

    @property
    def categories(self) -> list[str]:
        return self._column("category")

    @property
    def prices(self) -> list[float]:
        return self._column("price")

    @property
    def costs(self) -> list[float]:
        return self._column("cost")