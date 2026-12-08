class rooms:
    connected_rooms = ()

    def __init__(self, items=None, description="", obstacles=None,connected_rooms=None, noveds_qty=None):
        self.items = [] if items is None else list(items)
        self.description = description
        self.obstacles = [] if obstacles is None else list(obstacles)
        self.connected_rooms = list(type(self).connected_rooms if connected_rooms is None else connected_rooms)
        self.noveds_qty = 0 if noveds_qty is None else noveds_qty


class cafeteria(rooms):
    connected_rooms = ('rec_room', 'waiting_hall')


class rec_room(rooms):
    connected_rooms = ('cafeteria',)


class waiting_hall(rooms):
    connected_rooms = ('staircase', 'outside')


class outside(rooms):
    connected_rooms = ('waiting_hall',)


class ward(rooms):
    connected_rooms = ('office', 'experiment_room')


class office(rooms):
    connected_rooms = ('ward', 'archive')


class experiment_room(rooms):
    connected_rooms = ('ward',)


class archive(rooms):
    connected_rooms = ('office',)

class staircase(rooms):
    connected_rooms = ('waiting_hall',)
