from abc import ABC, abstractmethod


class Weapon(ABC):
    @abstractmethod
    def use(self):
        pass


class Sword(Weapon):
    def use(self):
        return "мечом"


class Axe(Weapon):
    def use(self):
        return "топором"


class Character(ABC):
    def __init__(self, weapon):
        self.weapon = weapon

    @abstractmethod
    def attack(self):
        pass


class Warrior(Character):
    def attack(self):
        return f"Воин атакует {self.weapon.use()}"


class Knight(Character):
    def attack(self):
        return f"Рыцарь атакует {self.weapon.use()}"