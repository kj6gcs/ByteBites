# ByteBites — UML Class Diagram (Revised)

This diagram reflects the actual Python implementation in [bytebites/](bytebites/)
(snake_case naming, Python types, `FoodItem` as a `@dataclass`).

```plantuml
@startuml ByteBites
skinparam classAttributeIconSize 0

class User {
  - name : str
  - purchase_history : list[Order]
  + place_order(order : Order) : None
  + is_returning_customer() : bool
}

class FoodItem <<dataclass>> {
  - name : str
  - price : float
  - category : str
  - popularity : int = 0
  + __str__() : str
}

class Menu {
  - items : list[FoodItem]
  + add_item(item : FoodItem) : None
  + filter_by_category(category : str) : list[FoodItem]
}

class Order {
  - items : list[FoodItem]
  + add_item(item : FoodItem) : None
  + get_total_cost() : float
}

User  "1" --> "0..*" Order     : places >
Menu  "1" o-- "0..*" FoodItem  : aggregates >
Order "1" *-- "1..*" FoodItem  : contains >
@enduml
```

## Relationships

- **User → Order** (association, 1 → 0..\*): `purchase_history` holds the user's
  orders; one-way, no back-reference.
- **Menu ◇→ FoodItem** (aggregation, 1 → 0..\*): the menu catalogs items, but they
  exist independently of the menu.
- **Order ◆→ FoodItem** (composition, 1 → 1..\*): an order is built from the
  selected items and exists to total them; an empty order is invalid.

`FoodItem` is the shared building block referenced by both `Menu` (the full
catalog) and `Order` (a user's selection).
