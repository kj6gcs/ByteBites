"""ByteBites data model classes."""

from dataclasses import dataclass


@dataclass(frozen=True)
class FoodItem:
    """A single item for sale. Tracks name, price, category, and popularity rating."""

    name: str
    price: float
    category: str
    popularity: int = 0

    def __str__(self) -> str:
        return f"{self.name} (${self.price:.2f}, {self.category})"


class Menu:
    """The full catalog of FoodItems. Supports filtering by category."""

    def __init__(self) -> None:
        self.items: set[FoodItem] = set()

    def add_item(self, item: FoodItem) -> None:
        self.items.add(item)

    def filter_by_category(self, category: str) -> set[FoodItem]:
        return {item for item in self.items if item.category == category}


class Order:
    """A single transaction. Groups selected items and computes total cost."""

    def __init__(self) -> None:
        self.items: set[FoodItem] = set()

    def add_item(self, item: FoodItem) -> None:
        self.items.add(item)

    def get_total_cost(self) -> float:
        return sum(item.price for item in self.items)


class User:
    """A ByteBites customer. Tracks name and purchase history."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.purchase_history: set[Order] = set()

    def place_order(self, order: Order) -> None:
        self.purchase_history.add(order)

    def is_returning_customer(self) -> bool:
        return len(self.purchase_history) > 0
