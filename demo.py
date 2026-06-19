"""Quick demo wiring the ByteBites classes together."""

from bytebites import FoodItem, Menu, Order, User


def main() -> None:
    # Build the catalog
    menu = Menu()
    menu.add_item(FoodItem("Spicy Burger", 8.50, "Mains", popularity=5))
    menu.add_item(FoodItem("Large Soda", 2.25, "Drinks", popularity=3))
    menu.add_item(FoodItem("Brownie", 3.75, "Desserts", popularity=4))

    print("Drinks on the menu:")
    for item in menu.filter_by_category("Drinks"):
        print(f"  - {item}")

    # A user picks items into an order
    user = User("Robert")
    print(f"\n{user.name} returning customer? {user.is_returning_customer()}")

    order = Order()
    order.add_item(menu.items[0])  # Spicy Burger
    order.add_item(menu.items[1])  # Large Soda
    user.place_order(order)

    print(f"Order total: ${order.get_total_cost():.2f}")
    print(f"{user.name} returning customer? {user.is_returning_customer()}")


if __name__ == "__main__":
    main()
