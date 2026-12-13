from abc import ABC, abstractmethod


class Unit(ABC):
    @abstractmethod
    def attack(self):
        pass


class ModernUnit(Unit):
    def attack(self):
        return "Современный юнит атакует"


class OldUnit:
    def hit(self):
        return "Старый юнит наносит удар"


class UnitAdapter(Unit):
    def __init__(self, old_unit):
        self.old_unit = old_unit

    def attack(self):
        return self.old_unit.hit()