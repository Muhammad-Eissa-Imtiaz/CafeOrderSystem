from menu_item import MenuItem

class FoodItem(MenuItem):
    def __init__(self, name: str, base_price: float, is_combo: bool = False):
        super().__init__(name, base_price)
        self._is_combo = is_combo

    def get_price(self) -> float:
        return self._base_price + 3.00 if self._is_combo else self._base_price

    def get_details(self) -> str:
        label = "(Combo)" if self._is_combo else "(Single)"
        return f"[Food]     {self._name} {label}  -  ${self.get_price():.2f}"

    def clone(self):
        return FoodItem(self._name, self._base_price, self._is_combo)