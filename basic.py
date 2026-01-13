from z3 import *

p1 = (Int('p1x'), Int('p1y'), [(0, 1), (0, 2), (1, 2)])
p2 = (Int('p2x'), Int('p2y'), [(0, -1)])
p3 = (Int('p3x'), Int('p3y'), [(0, -1), (0, 1)])

ps = [p1, p2, p3]

ROWS, COLS = 3, 3

def fields(p):
    x, y, ofs = p
    return [(x, y)] + [(x + ofsx, y + ofsy) for ofsx, ofsy in ofs]

def constrain_to_board(field):
    x, y = field
    return And(x >= 0, x < COLS, y >= 0, y < ROWS)

def not_overlap(field1, field2):
    x1, y1 = field1
    x2, y2 = field2
    return Not(And(x1 == x2, y1 == y2))

s = Solver()

for p in ps:
    for f in fields(p):
        s.add(constrain_to_board(f))

def not_overlap_pieces(p1, p2):
    for f1 in fields(p1):
        for f2 in fields(p2):
            s.add(not_overlap(f1, f2))

not_overlap_pieces(p1, p2)
not_overlap_pieces(p2, p3)
not_overlap_pieces(p1, p3)

print(s.check())
print(s.model())
