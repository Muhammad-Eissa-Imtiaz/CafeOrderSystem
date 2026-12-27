from menu_item import MenuItem

class Order:
    # Class-level (static) variable shared across all Order objects
    next_order_id = 1001

    def __init__(self, items=None):
        self._order_id = Order.next_order_id
        Order.next_order_id += 1
        self._items: list[MenuItem] = items if items is not None else []

    def __iadd__(self, new_item: MenuItem):
        """Operator Overloading: order += new_item"""
        if not isinstance(new_item, MenuItem):
            raise TypeError("Only MenuItem objects can be added to an Order.")
        self._items.append(new_item)
        return self

    def __copy__(self):
        """Shallow copy (copies list reference, not items)."""
        return Order(self._items)

    def deep_copy(self):
        """Deep Copy: clones every MenuItem into a completely separate Order."""
        cloned_items = [item.clone() for item in self._items]
        return Order(cloned_items)

    def calculate_total(self) -> float:
        return sum(item.get_price() for item in self._items)  # Polymorphic call

    def __str__(self) -> str:
        """Operator Overloading for print(order)"""
        lines = [
            "\n====================================",
            f"          RECEIPT #{self._order_id}",
            "===================================="
        ]
        if not self._items:
            lines.append("  (No items in this order)")
        else:
            for i, item in enumerate(self._items, start=1):
                lines.append(f"  {i}. {item.get_details()}")  # Polymorphic call
        lines.append("------------------------------------")
        lines.append(f"  TOTAL: ${self.calculate_total():.2f}")
        lines.append("====================================")
        return "\n".join(lines)