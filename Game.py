import random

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
            items=[items["Junk"], items["Key"]],
        ),
        "outside": Room.outside(description="Outside the building."),
        "ward": Room.ward(
            description="The ward.",
            items=[items["Band-aids"]],
        ),
        "office": Room.office(description="The office."),
        "experiment_room": Room.experiment_room(
            description="The experiment room.",
            items=[items["Hammer"]],
        ),
        "archive": Room.archive(
            description="The archive.",
            items=[items["Patient files"]],
        ),
        "staircase": Room.staircase(
            description="A one way staircase. Seems like it leads to Hell.",
            items=[items["Axe"]],
        ),
        "basement": Room.basement(description="The basement. It is reminiscent of Hell itself.\nYou can't seem to leave here.")
    }


class Game:
    def __init__(self):
        self._health = 100
        self.rooms = create_rooms()
        self.current_room = self.rooms["experiment_room"]
        self.inventory = []

    def is_dead(self) -> bool:
        return self._health <= 0

    def check_item(self, item_name):
        item = items.get(item_name)
        if item is None:
            return f"There is no item called {item_name}."
        return item.get_description()

    def find_item(self, item_name):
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

        if "healing" in properties:
            self._health += properties["healing"]
            print(f"You healed {properties['healing']} health. Your health is now {self._health}.")

        if item.is_used_up():
            self.inventory.remove(item)

        return properties

    def look(self):
        print(self.current_room.description)
        exits = [
            f"{DIRECTION_NAMES[direction]} ({direction})"
            for direction in self.current_room.connected_rooms
        ]
        if self.current_room is not self.rooms["basement"]:
            print(f"Exits: {', '.join(exits)}")

    def move(self, direction):
        room_name = self.current_room.connected_rooms.get(direction)
        if room_name is None:
            print("You can't go that way.")
            return

        needed_item = self.current_room.locked_exits.get(direction)
        if needed_item is not None:
            if self.find_item(needed_item) is None:
                print("The door is locked.")
                return
            del self.current_room.locked_exits[direction]
            print(f"You unlock the door with the {needed_item}.")

        self.current_room = self.rooms[room_name]
        self.look()

    def search(self):
        hidden = self.current_room.hidden_exits
        if not hidden:
            print("You search the room but find nothing.")
            return
        for direction, room_name in hidden.items():
            self.current_room.connected_rooms[direction] = room_name
            print("You find a secret door!")
        hidden.clear()

    def take_item(self, item_name):
        for item in self.current_room.items:
            if item.get_name().lower() == item_name.lower():
                self.current_room.items.remove(item)
                self.inventory.append(item)
                print(f"You picked up the {item.get_name()}.")
                return
        print(f"There is no {item_name} here.")

    def show_inventory(self):
        if not self.inventory:
            print("Your inventory is empty.")
            return
        for item in self.inventory:
            print(f"- {item.get_name()}")


DIRECTIONS = {
    "n": "n", "north": "n",
    "s": "s", "south": "s",
    "e": "e", "east": "e",
    "w": "w", "west": "w",
    "u": "u", "up": "u",
    "d": "d", "down": "d",
}

DIRECTION_NAMES = {
    "n": "north", "s": "south", "e": "east",
    "w": "west", "u": "up", "d": "down",
}

HELP_TEXT = """Commands:
  n / s / e / w        move north, south, east or west
  u / d                go up or down stairs
  l, look              describe the room you're in
  f, search            search the room for anything hidden
  t, take <item>       pick up an item (also: get, grab)
  use <item>           use an item (also: eat, drink)
  c, check <item>      read an item's description (also: x, examine)
  i, inventory         list what you're carrying (also: inv)
  hp, health           show your health
  h, help              show this list (also: ?)
  q, quit              exit the game"""


def main():
    new_game = Game()
    print("THE DESTRUCTION OF NOVED")
    print("Type 'help' to see commands.\n")
    new_game.look()

    while not new_game.is_dead():
        command = input("\n> ").strip()
        if not command:
            continue

        verb, _, target = command.partition(" ")
        verb = verb.lower()
        target = target.strip()

        if verb == "q" or verb == "quit":
            print("Goodbye.")
            break
        elif verb in ("h", "help", "?"):
            print(HELP_TEXT)
        elif verb in ("l", "look"):
            new_game.look()
        elif verb in DIRECTIONS:
            new_game.move(DIRECTIONS[verb])
        elif verb in ("f", "search"):
            new_game.search()
        elif verb in ("t", "take", "get", "grab"):
            new_game.take_item(target)
        elif verb in ("use", "eat", "drink"):
            new_game.use_item(target)
        elif verb in ("c", "x", "check", "examine"):
            print(new_game.check_item(target))
        elif verb in ("inventory", "inv", "i"):
            new_game.show_inventory()
        elif verb in ("hp", "health"):
            print(f"Health: {new_game._health}")
        else:
            print("Unknown command. Type 'help' to see commands.")

    if new_game.is_dead():
        print("You are dead.\n\nGAME OVER")


main()