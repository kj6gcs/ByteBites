"""Temporary smoke test — verify all four ByteBites classes with realistic sample data."""

from models import FoodItem, Menu, Order, User

# --- Sample FoodItems (multiple categories per spec: Entrees, Drinks, Desserts) ---
spicy_burger  = FoodItem(name="Spicy Burger",   price=8.99, category="Entrees",  popularity=4)
veggie_wrap   = FoodItem(name="Veggie Wrap",     price=7.49, category="Entrees",  popularity=3)
large_soda    = FoodItem(name="Large Soda",      price=2.49, category="Drinks",   popularity=3)
iced_tea      = FoodItem(name="Iced Tea",        price=2.99, category="Drinks",   popularity=2)
cookie        = FoodItem(name="Cookie",          price=1.25, category="Desserts", popularity=5)
brownie       = FoodItem(name="Brownie",         price=1.75, category="Desserts", popularity=4)

print("=== FoodItem ===")
for item in [spicy_burger, veggie_wrap, large_soda, iced_tea, cookie, brownie]:
    print(f"  {item.name:<16} ${item.price:.2f}  category={item.category:<10} popularity={item.popularity}")

# --- Menu: add all items, then filter by category ---
menu = Menu()
for item in [spicy_burger, veggie_wrap, large_soda, iced_tea, cookie, brownie]:
    menu.add_item(item)

print("\n=== Menu ===")
print(f"  all items:")
for item in menu.items:
    print(f"    {item}")
print(f"  filter Drinks:")
for item in menu.filter_by_category("Drinks"):
    print(f"    {item}")
print(f"  filter Desserts:")
for item in menu.filter_by_category("Desserts"):
    print(f"    {item}")

# --- Order: a customer picks two items ---
order1 = Order()
order1.add_item(spicy_burger)
order1.add_item(large_soda)

print("\n=== Order ===")
print(f"  items:")
for item in order1.items:
    print(f"    {item}")
print(f"  total cost: ${order1.get_total_cost():.2f}")

# --- User: place the order, check returning customer status ---
alice = User(name="Alice")
print("\n=== User (before order) ===")
print(f"  name:               {alice.name}")
print(f"  purchase_history:   {alice.purchase_history}")
print(f"  returning customer: {alice.is_returning_customer()}")

alice.place_order(order1)

print("\n=== User (after order) ===")
print(f"  purchase_history:   {alice.purchase_history}")
print(f"  returning customer: {alice.is_returning_customer()}")
