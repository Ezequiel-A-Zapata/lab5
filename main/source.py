from proxy import InventoryProxy
from bridge import Warrior, Knight, Sword, Axe
from adapter import ModernUnit, OldUnit, UnitAdapter


print("Proxy")

player = InventoryProxy("player")
admin = InventoryProxy("admin")

print("Игрок:", player.open())
print("Администратор:", admin.open())


print("\nBridge")

warrior = Warrior(Sword())
knight = Knight(Axe())

print(warrior.attack())
print(knight.attack())

warrior.weapon = Axe()
knight.weapon = Sword()

print(warrior.attack())
print(knight.attack())


print("\nAdapter")

modern_unit = ModernUnit()
old_unit = OldUnit()
adapted_unit = UnitAdapter(old_unit)

print(modern_unit.attack())
print(adapted_unit.attack())