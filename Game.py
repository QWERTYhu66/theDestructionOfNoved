from Combat import Combat
from Item import Item, Consumable, Weapon
from Monsters import Noved
from Obstacles import Obstacle
from Player import Player
from Room import Room

class Game:
    def __init__(self, health: float, self_confidence: float, item_count: int, strength: float, skills: str):
        self._health = health 
        self._self_confidence = self_confidence
        self._item_count = item_count 
        self._strength = strength 
        self._skills = skills

    def is_dead(self) -> bool:
        return self._health <= 0
    def check_item(self):
        
