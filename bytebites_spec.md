Client Feature Request
We need to build the backend logic for the ByteBites app. The system needs to manage our customers, tracking their names and their past purchase history so the system can verify they are real users.

These customers need to browse specific food items (like a "Spicy Burger" or "Large Soda"), so we must track the name, price, category, and popularity rating for every item we sell.

We also need a way to manage the full collection of items — a digital list that holds all items and lets us filter by category such as "Drinks" or "Desserts".

Finally, when a user picks items, we need to group them into a single transaction. This transaction object should store the selected items and compute the total cost.

# Candidate Classes

- **Customer** — represents a real user; tracks their name and past purchase history (used to verify they are a real user).
- **FoodItem** — a single item for sale; tracks name, price, category, and popularity rating.
- **Menu** — the full collection of items; holds all FoodItems and supports filtering by category (e.g., "Drinks", "Desserts").
- **Order** — a single transaction; stores the selected items the user picked and computes the total cost.

# UML Class Diagram

```plantuml
@startuml ByteBites
class User {
  - name : String
  - purchaseHistory : List<Order>
  + isReturningCustomer() : boolean
  + placeOrder(order : Order) : void
}

class FoodItem {
  - name : String
  - price : double
  - category : String
  - popularity : int
}

class Menu {
  - items : List<FoodItem>
  + addItem(item : FoodItem) : void
  + filterByCategory(category : String) : List<FoodItem>
}

class Order {
  - items : List<FoodItem>
  + addItem(item : FoodItem) : void
  + getTotalCost() : double
}

Menu  "1" o-- "0..*" FoodItem  : aggregates >
Order "1" *-- "1..*" FoodItem  : contains >
User  "1" --> "0..*" Order     : places >
@enduml
```

## Relationships

- **User → Order** (association, 1 → 0..*): a user places orders and keeps them as purchase history. One-way — orders need no back-reference.
- **Menu ◇→ FoodItem** (aggregation, 1 → 0..*): the menu catalogs items, but items exist independently of the menu.
- **Order ◆→ FoodItem** (composition, 1 → 1..*): an order is built from the selected items and exists to total them; an empty order is invalid.

`FoodItem` is the shared building block referenced by both `Menu` (the full catalog) and `Order` (a user's selection).