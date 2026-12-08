class Item:
    def __init__(self, name, description, properties):
        self._name = name
        self._description = description
        self._properties = properties

    def get_name(self):
        return self._name

    def get_description(self):
        return self._description

    def get_properties(self):
        return self._properties

    def use_item(self, item_name):
        if self._name.lower() == item_name.lower():
            print(f"You used the {self._name}.")
            print(f"Description: {self._description}")
            return self._properties

        print(f"You don't have an item called {item_name}.")
        return None

    def __str__(self):
        return f"This item is {self._name}"


# Print("each item should be invidivdually classfied like axe = Item(...)")
# items = [
#     # Consumables/item list 
#     Item("Water", "Restores a small amount of health.",
#          {"type": "consumable", "healing": 10}),

#     Item("Band-aids", "Restores some health.",
#          {"type": "consumable", "healing": 25}),

#     Item("Vending machine chips", "Restores a small amount of health.",
#          {"type": "consumable", "healing": 10}),

#     Item("Bread", "Restores some health.",
#          {"type": "consumable", "healing": 15}),

#     # Weapons
#     Item("Axe", "A heavy weapon that deals strong damage.",
#          {"type": "weapon", "damage": 30}),

#     Item("Kitchen knife", "A small weapon that deals damage.",
#          {"type": "weapon", "damage": 20}),

#     Item("Hammer", "A heavy tool that can be used as a weapon.",
#          {"type": "weapon", "damage": 25}),

#     # Other items
#     Item("Key", "A key that can unlock a locked door.",
#          {"type": "other", "unlocks": "locked door"}),

#     Item("Junk/trash", "Discarded rubbish with no known use.",
#          {"type": "other", "useful": False}),

#     Item("Patient files", "Files that may reveal clues about your memory.",
#          {"type": "other", "reveals_clue": True})
# ]


# # Example: use the axe
# axe = items[4]
# properties = axe.use_item("axe")
# print(properties)
