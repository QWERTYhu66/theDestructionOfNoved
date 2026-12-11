class rooms:
    connected_rooms = {}
    locked_exits = {}
    hidden_exits = {}

    def __init__(self, items=None, description="", obstacles=None,connected_rooms=None, noveds_qty=None):
        self.items = [] if items is None else list(items)
        self.description = description
        self.obstacles = [] if obstacles is None else list(obstacles)
        self.connected_rooms = dict(type(self).connected_rooms if connected_rooms is None else connected_rooms)
        self.locked_exits = dict(type(self).locked_exits)
        self.hidden_exits = dict(type(self).hidden_exits)
        self.noveds_qty = 0 if noveds_qty is None else noveds_qty


class cafeteria(rooms):
    connected_rooms = {'w': 'waiting_hall', 's': 'rec_room'}


class rec_room(rooms):
    connected_rooms = {'n': 'cafeteria'}


class waiting_hall(rooms):
    connected_rooms = {'w': 'outside', 'e': 'cafeteria', 's': 'staircase'}


class outside(rooms):
    connected_rooms = {'e': 'waiting_hall'}


class ward(rooms):
    connected_rooms = {'w': 'office', 's': 'experiment_room', 'e': 'staircase'}
    locked_exits = {'w': 'Key'}


class office(rooms):
    connected_rooms = {'e': 'ward'}
    hidden_exits = {'s': 'archive'}


class experiment_room(rooms):
    connected_rooms = {'n': 'ward'}


class archive(rooms):
    connected_rooms = {'n': 'office'}

class staircase(rooms):
    connected_rooms = {'n': 'waiting_hall', 'w': 'ward', 'd': 'basement'}

class basement(rooms):
    connected_rooms = {}