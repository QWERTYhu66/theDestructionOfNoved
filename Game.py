from Item import Item, items
from Player import Player
import Room
# from Combat import Combat        # Combat.py is empty for now
# from Monsters import Noved       # Monsters.py is empty for now
# from Obstacles import Obstacle   # Obstacles.py is empty for now

def create_rooms():
    return {
        "cafeteria": Room.cafeteria(
            description="The cafeteria.",
            items=[items["Bread"], items["Water"], items["Kitchen knife"]],
        ),
        "rec_room": Room.rec_room(
            description="The recreation room.",
            items=[items["Vending machine chips"]],
        ),
        "waiting_hall": Room.waiting_hall(
            description="The waiting hall.",
            items=[items["Junk"]],
        ),
        "outside": Room.outside(description="Outside the building."),
        "ward": Room.ward(
            description="The ward.",
            items=[items["Band-aids"]],
        ),
        "office": Room.office(
            description="The office.",
            items=[items["Key"]],
        ),
        "experiment_room": Room.experiment_room(
            description="The experiment room.",
            items=[items["Hammer"]],
        ),
        "archive": Room.archive(
            description="The archive.",
            items=[items["Patient files"]],
        ),
        "staircase": Room.staircase(
            description="The staircase.",
            items=[items["Axe"]],
        ),
    }


class Game:
    def __init__(self, health: float, self_confidence: float, item_count: int, strength: float, skills: str):
        self._health = health
        self._self_confidence = self_confidence
        self._item_count = item_count
        self._strength = strength
        self._skills = skills
        self.rooms = create_rooms()
        self.current_room = self.rooms["cafeteria"]
        self.inventory = []

    def is_dead(self) -> bool:
        return self._health <= 0

    def check_item(self, item_name):
        item = items.get(item_name)
        if item is None:
            return f"There is no item called {item_name}."
        return item.get_description()

    def find_item(self, item_name):
        """Return the item in the inventory with this name, or None."""
        for item in self.inventory:
            if item.get_name().lower() == item_name.lower():
                return item
        return None

    def use_item(self, item_name):
        item = self.find_item(item_name)
        if item is None:
            print(f"You don't have an item called {item_name}.")
            return None

        properties = item.use_item()
        if properties is None:
            return None

        # Apply the item's effect
        if "healing" in properties:
            self._health += properties["healing"]
            print(f"You healed {properties['healing']} health. Health is now {self._health}.")

        # Destroy the item once it is used up
        if item.is_used_up():
            self.inventory.remove(item)
            self._item_count -= 1
            print(f"The {item.get_name()} is gone.")

        return properties