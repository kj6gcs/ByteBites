"""The full catalog of items, filterable by category."""

from .food_item import FoodItem


class Menu:
    """Aggregates FoodItems. Items exist independently of the menu."""

    def __init__(self) -> None:
        self.items: list[FoodItem] = []

    def add_item(self, item: FoodItem) -> None:
        self.items.append(item)

    def filter_by_category(self, category: str) -> list[FoodItem]:
        """Return all items in a category, e.g. "Drinks" or "Desserts"."""
        return [item for item in self.items if item.category == category]
