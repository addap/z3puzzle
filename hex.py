from tkinter import *
from tkinter import ttk
import math

BOARD_SIZE = 50
PIECE_SIZE = 40

class Shape:
    def __init__(self, fields, color, size):
        self.color = color
        self.fields = fields
        self.size = size

    def draw(self, cv, **kwargs):
        for f in self.fields:
            draw_hex(cv, f, self.size, self.color, **kwargs)

class Board(Shape):
    def __init__(self, fields):
        super().__init__(fields, "brown", BOARD_SIZE)

class Piece(Shape):
    def __init__(self, fields, color, id):
        super().__init__(fields, color, PIECE_SIZE)
        self.id = id

    def draw(self, cv):
        super().draw(cv, id=self.id)


def hex_dimensions(size):
    width = math.sqrt(3) * size
    height = 2 * size
    return (width, height)

def coord_to_canvas(q, r):
    width, height = hex_dimensions(BOARD_SIZE)
    horiz = width
    vert = 3 / 4 * height
    x = q * horiz + r * horiz / 2
    y = r * vert
    return (x, y)

def canvas_dimensions(cv):
    width = cv.winfo_width()
    height = cv.winfo_height()
    center = (width/2, height/2)
    return center

def draw_hex(cv: Canvas, coord, size, color, id: None | int = None):
    width, height = hex_dimensions(size)
    dx = width / 2
    dy = height / 4
    q, r = coord
    center_x, center_y = canvas_dimensions(cv)
    x, y = coord_to_canvas(q, r)
    x, y = center_x + x, center_y + y
    verts = [(x - dx, y - dy), (x, y - 2*dy), (x + dx, y - dy), (x + dx, y + dy), (x, y + 2*dy), (x-dx, y + dy)]
    cv.create_polygon(verts, fill=color, outline="black")
    if id is not None:
        cv.create_text(x, y, text=id)

class Game:
    def __init__(self, board_fields):
        self.colors = ["peru", "tomato", "salmon", "pink", "yellow", "red", "green", "blue", "lime green", "chocolate"
                       "lavender", "indigo", "gold", "fuchsia", "cyan", "crimson", "coral", "bisque", "aquamarine", "orange"]
        self.board = Board(board_fields)
        self.piece_id = 0
        self.pieces = []

    def add_piece(self, piece_fields):
        color = self.colors[0]
        self.colors = self.colors[1:]
        id = self.piece_id
        self.piece_id += 1
        self.pieces.append(Piece(piece_fields, color, id))

    def draw(self):
        root = Tk()
        canvas = Canvas(root, bg="white")
        canvas.pack(expand=1, fill="both")
        root.update()

        self.board.draw(canvas)
        for p in self.pieces:
            p.draw(canvas)

        root.mainloop()

if __name__ == "__main__":
    board = []
    for q in range(-5, 6):
        for r in range(-5, 6):
            if abs(q + r) <= 5:
                board.append((q, r))

    piece = [(-1, 0), (-2, 0), (-2, 1), (-2, 2)]

    game = Game(board)
    game.add_piece(piece)
    game.draw()