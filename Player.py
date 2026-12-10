class Player:
    def __init__(self, name, health=100, level=1):
        self.name = name
        self.health = health
        self.level = level

    def take_damage(self, damage):
        self.health -= damage
        if self.health < 0:
            self.health = 0

    def is_alive(self):
        return self.health > 0

    def level_up(self):
        self.level += 1
        self.health += 10 

    def __str__(self):
        return f"Player: {self.name}, Health: {self.health}, Level: {self.level}"
    