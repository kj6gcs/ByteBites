# ByteBites — UML Class Diagram (Draft)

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

- **User -> Order** (association, 1 -> 0..*): a user places orders and keeps them as purchase history. One-way — orders need no back-reference.
- **Menu <>-> FoodItem** (aggregation, 1 -> 0..*): the menu catalogs items, but items exist independently of the menu.
- **Order *-> FoodItem** (composition, 1 -> 1..*): an order is built from the selected items and exists to total them; an empty order is invalid.

`FoodItem` is the shared building block referenced by both `Menu` (the full catalog) and `Order` (a user's selection).
