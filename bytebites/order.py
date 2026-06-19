"""A single transaction: the items a user selected and their total cost."""

from .food_item import FoodItem


class Order:
    """Composed of the selected FoodItems; exists to total them."""

    def __init__(self) -> None:
        self.items: list[FoodItem] = []

    def add_item(self, item: FoodItem) -> None:
        self.items.append(item)

    def get_total_cost(self) -> float:
        return sum(item.price for item in self.items)
