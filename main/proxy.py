from abc import ABC, abstractmethod


class Inventory(ABC):
    @abstractmethod
    def open(self):
        pass


class GameInventory(Inventory):
    def open(self):
        return "Инвентарь открыт: меч, броня, золото"


class InventoryProxy(Inventory):
    def __init__(self, role):
        self.role = role
        self.inventory = GameInventory()

    def open(self):
        if self.role == "admin":
            return self.inventory.open()

        return "Доступ запрещён"