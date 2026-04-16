class itemDefault:
    def __init__(self):
        self.name = "item"
        self.effect = "attack"
        self.effectValue = 0
        self.description = "item description"

    def useItem(self):
        print(f"{self.name} has been used, {self.effect} increased by {self.effectValue}")


# 1. Malefic Gun
class MaleficGun(itemDefault):
    def __init__(self):
        super().__init__()
        self.name = "Malefic Gun"
        self.effect = "Physical Attack & Attack Speed"
        self.effectValue = 40

# 2. Sea Halberd
class SeaHalberd(itemDefault):
    def __init__(self):
        super().__init__()
        self.name = "Sea Halberd"
        self.effect = "Reduce Healing"
        self.effectValue = 50

# 3. Hunter Strike
class HunterStrike(itemDefault):
    def __init__(self):
        super().__init__()
        self.name = "Hunter Strike"
        self.effect = "Movement Speed"
        self.effectValue = 30

# 4. Blade of Despair
class BladeOfDespair(itemDefault):
    def __init__(self):
        super().__init__()
        self.name = "Blade of Despair"
        self.effect = "Physical Attack"
        self.effectValue = 160

# 5. Endless Battle
class EndlessBattle(itemDefault):
    def __init__(self):
        super().__init__()
        self.name = "Endless Battle"
        self.effect = "True Damage & Lifesteal"
        self.effectValue = 70


# Contoh penggunaan
item1 = MaleficGun()
item1.useItem()

item2 = BladeOfDespair()
item2.useItem()