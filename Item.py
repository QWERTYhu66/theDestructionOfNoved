class Item:
    def __init__(self, name, description, properties):
        self._name = name
        self._description = description
        self._properties = properties
        self._itemType = self._properties.get("type")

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
        return f"This item is {self._name}. It is a {self._itemType}."


# Consumables
water = Item(
    "Water", "Restores a small amount of health.",
    {"type": "consumable", "healing": 10}
)
band_aids = Item(
    "Band-aids", "Restores some health.",
    {"type": "consumable", "healing": 25},
)
vending_machine_chips = Item(
    "Vending machine chips", "Restores a small amount of health.",
    {"type": "consumable", "healing": 10},
)
bread = Item(
    "Bread", "Restores some health.",
    {"type": "consumable", "healing": 15},
)

# Weapons
axe = Item(
    "Axe", "A heavy weapon that deals strong damage.",
    {"type": "weapon", "damage": 30},
)
kitchen_knife = Item(
    "Kitchen knife", "A small weapon that deals damage.",
    {"type": "weapon", "damage": 20},
)
hammer = Item(
    "Hammer", "A heavy tool that can be used as a weapon.",
    {"type": "weapon", "damage": 25},
)

# Other items
key = Item(
    "Key", "A key that can unlock a locked door.",
    {"type": "other", "unlocks": "locked door"},
)
junk_trash = Item(
    "Junk/trash", "Discarded rubbish with no known use.",
    {"type": "other", "useful": False},
)
patient_files = Item(
    "Patient files", "Files that may reveal clues about your memory.",
    {"type": "other", "reveals_clue": True},
)

items = {
    "Water": water,
    "Band-aids": band_aids,
    "Vending machine chips": vending_machine_chips,
    "Bread": bread,
    "Axe": axe,
    "Kitchen knife": kitchen_knife,
    "Hammer": hammer,
    "Key": key,
    "Junk": junk_trash,
    "Patient files": patient_files,
}

# Example: use the axe
axe = Item("Axe", "Is an axe.", {"type": "weapon", "damage": 20})
properties = axe.use_item("axe")
print(properties)
print(axe)
