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
