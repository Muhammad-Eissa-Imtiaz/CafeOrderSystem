from menu_item import MenuItem

class Beverage(MenuItem):
    def __init__(self, name: str, base_price: float, size: str = 'M', is_cold: bool = False):
        super().__init__(name, base_price)
        self._size = size.upper()
        self._is_cold = is_cold

    def get_price(self) -> float:
        if self._size == 'L':
            return self._base_price + 1.50
        elif self._size == 'S':
            return self._base_price - 0.50
        return self._base_price  # 'M'

    def get_details(self) -> str:
        temp = "Cold" if self._is_cold else "Hot"
        return f"[Beverage] {self._name} ({self._size}, {temp})  -  ${self.get_price():.2f}"

    def clone(self):
        return Beverage(self._name, self._base_price, self._size, self._is_cold)