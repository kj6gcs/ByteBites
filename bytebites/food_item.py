"""A single item ByteBites sells (e.g. "Spicy Burger", "Large Soda")."""

from dataclasses import dataclass


@dataclass
class FoodItem:
    """Shared building block referenced by both the Menu and an Order."""

    name: str
    price: float
    category: str
    popularity: int = 0  # rating, e.g. 0-5

    def __str__(self) -> str:
        return f"{self.name} (${self.price:.2f}, {self.category})"
