class rooms():
    def __init__(self,items,description,obstacles,connected_rooms,noveds_qty):
        self.items = items
        self.description = description
        self.obstacles = obstacles
        self.connected_rooms = connected_rooms
        self.noveds_qty = noveds_qty
        
class cafeteria(rooms):

    items = []
    connected_rooms = ['rec_room','waiting_hall']
    obstacles = []
    noveds_qty = []
    description = ""

class rec_room(rooms):

    items = []
    connected_rooms = ['cafeteria']
    obstacles = []
    noveds_qty = []
    description = ""

class waiting_hall('rooms'):

    items = []
    connected_rooms = ['staircase','outside']
    obstacles = []
    noveds_qty = []
    description = ""

class outside(rooms):

    items = []
    connected_rooms = ['waiting_hall']
    obstacles=[]
    noveds_qty=[]
    description = ""


class ward(rooms):
    items = []
    connected_rooms = ['office','experiment_room']
    obstacles = []
    noveds_qty = []
    description = ""


class office(rooms):
    items = []
    connected_rooms = ['ward','archive']
    obstacles = []
    noveds_qty = []
    description = ""

class ward(rooms):
    items = []
    connected_rooms = ['office']
    obstacles = []
    noveds_qty = []
    description = ""

class experiment_room(rooms):
    items = []
    connected_rooms = ['ward']
    obstacles = []
    noveds_qty = []
    description = ""

class archive(rooms):
    items = []
    connected_rooms = ['office']
    obstacles = []
    noveds_qty = []
    description = ""