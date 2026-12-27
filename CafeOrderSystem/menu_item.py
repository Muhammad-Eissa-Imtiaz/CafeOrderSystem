from abc import ABC, abstractmethod

class MenuItem(ABC):
    """Abstract base class for all menu items."""
    def __init__(self, name: str, base_price: float):
        self._name = name
        self._base_price = base_price

    @property
    def name(self) -> str:
        """Read-only property (encapsulation)."""
        return self._name

    @abstractmethod
    def get_price(self) -> float:
        pass

    @abstractmethod
    def get_details(self) -> str:
        pass

    @abstractmethod
    def clone(self):
        """Helper for safe deep copying."""
        pass