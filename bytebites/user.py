"""A ByteBites customer, tracked by name and past purchase history."""

from .order import Order


class User:
    """Places orders and keeps them as purchase history."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.purchase_history: list[Order] = []

    def place_order(self, order: Order) -> None:
        self.purchase_history.append(order)

    def is_returning_customer(self) -> bool:
        """A real, verified user has at least one past purchase."""
        return len(self.purchase_history) > 0
