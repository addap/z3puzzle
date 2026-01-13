from hex import Game
from z3 import *
from datetime import datetime

set_param("parallel.enable", True)
set_param("parallel.threads.max", 16)
set_param("verbose", 2)

RADIUS = 5

def rotate_coords(coords, rot):
    # rotation is clockwise
    # base vector (1, 0) -> (-1, 1)
    # base vector (0, 1) -> (-1, 0)
    # => q' = -q-r
    #    r' = q
    if rot == 0:
        pass
    elif rot == 1:
        coords = [(-q-r, q) for q, r in coords]
    elif rot == 2:
        coords = [(-q-r, q) for q, r in coords]
        coords = [(-q-r, q) for q, r in coords]
    else:
        raise ValueError("malformed rotation")

    return coords

class VPiece:
    def __init__(self, id, coords):
        self.vq = Int(f"p{id}_q")
        self.vr = Int(f"p{id}_r")
        self.rot = Bools(f"p{id}_rot0 p{id}_rot1 p{id}_rot2")
        self.coords = coords
        self.id = id

    def fields(self, rot):
        coords = rotate_coords(self.coords, rot)
        return [(self.vq + q, self.vr + r) for q, r in coords]

    def model(self, m) -> list[tuple[int, int]]:
        if m[self.rot[0]]:
            coords = rotate_coords(self.coords, 0)
        elif m[self.rot[1]]:
            coords = rotate_coords(self.coords, 1)
        elif m[self.rot[2]]:
            coords = rotate_coords(self.coords, 2)
        else:
            raise ValueError("One rotation must be true")

        vq, vr = m[self.vq].as_long(), m[self.vr].as_long()
        coords = [(vq + q, vr + r) for q, r in coords]
        print(f"Piece {self.id} should be at: {coords}")
        return coords


#  ┌┐┌┐   
#  └┘└┘   
# ┌┐┌┐┌┐┌┐
# x┘└┘└┘└┘
p0 = VPiece(0, [(0, 0), (1, 0), (2, 0), (3, 0), (1, -1), (2, -1)])

# ┌┐┌┐┌┐
# x┘└┘└┘
#  ┌┐┌┐ 
#  └┘└┘ 
p1 = VPiece(1, [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1)])

#   ┌┐┌┐
#   x┘└┘
#    ┌┐ 
#    └┘ 
# ┌┐┌┐  
# └┘└┘  
p2 = VPiece(2, [(0, 0), (1, 0), (0, 1), (-1, 2), (-2, 2)])

# ┌┐┌┐┌┐┌┐
# x┘└┘└┘└┘
p3 = VPiece(3, [(0, 0), (1, 0), (2, 0), (3, 0)])

# ┌┐┌┐┌┐
# x┘└┘└┘
#  ┌┐   
#  └┘   
p4 = VPiece(4, [(0, 0), (1, 0), (2, 0), (0, 1)])

#  ┌┐   
#  └┘   
# ┌┐┌┐┌┐
# x┘└┘└┘
p5 = VPiece(5, [(0, 0), (1, 0), (2, 0), (1, -1)])

# ┌┐┌┐┌┐
# x┘└┘└┘
#    ┌┐ 
#    └┘ 
p6 = VPiece(6, [(0, 0), (1, 0), (2, 0), (1, 1)])

#    ┌┐
#    └┘
# ┌┐┌┐ 
# x┘└┘ 
p7 = VPiece(7, [(0, 0), (1, 0), (2, -1)])

#  ┌┐┌┐
#  └┘└┘
# ┌┐┌┐ 
# x┘└┘ 
p8 = VPiece(8, [(0, 0), (1, 0), (1, -1), (2, -1)])

# ┌┐┌┐┌┐┌┐
# x┘└┘└┘└┘
#    ┌┐┌┐ 
#    └┘└┘ 
p9 = VPiece(9, [(0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (2, 1)])

#  ┌┐┌┐ 
#  └┘└┘ 
# ┌┐┌┐┌┐
# x┘└┘└┘
p10 = VPiece(10, [(0, 0), (1, 0), (2, 0), (1, -1), (2, -1)])

#  ┌┐┌┐   
#  └┘└┘   
# ┌┐┌┐┌┐┌┐
# x┘└┘└┘└┘
p11 = VPiece(11, [(0, 0), (1, 0), (2, 0), (3, 0), (1, -1), (2, -1)])

# ┌┐┌┐ 
# x┘└┘ 
#  ┌┐┌┐
#  └┘└┘
p12 = VPiece(12, [(0, 0), (1, 0), (0, 1), (1, 1)])

#   ┌┐┌┐ 
#   └┘└┘ 
#  ┌┐┌┐┌┐
#  x┘└┘└┘
# ┌┐┌┐   
# └┘└┘   
p13 = VPiece(13, [(0, 0), (1, 0), (2, 0), (1, -1), (2, -1), (-1, 1), (0, 1)])

#   ┌┐  
#   └┘  
#  ┌┐┌┐ 
#  └┘└┘ 
# ┌┐┌┐┌┐
# x┘└┘└┘
p14 = VPiece(14, [(0, 0), (1, 0), (2, 0), (1, -1), (2, -1), (2, -2)])

# ┌┐┌┐┌┐
# x┘└┘└┘
#  ┌┐┌┐ 
#  └┘└┘ 
#   ┌┐  
#   └┘  
p15 = VPiece(15, [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (0, 2)])

#    ┌┐ 
#    └┘ 
# ┌┐┌┐┌┐
# x┘└┘└┘
#  ┌┐┌┐ 
#  └┘└┘ 
p16 = VPiece(16, [(0, 0), (1, 0), (2, 0), (2, -1), (0, 1), (1, 1)])

#  ┌┐    
#  └┘    
# ┌┐┌┐┌┐ 
# x┘└┘└┘ 
#  ┌┐  ┌┐
#  └┘  └┘
p17 = VPiece(17, [(0, 0), (1, 0), (2, 0), (1, -1), (0, 1), (2, 1)])

ps = [p0, p1, p2, p3, p4, p5, 
      p6, p7, p8, p9, p10, p11,
      p12, p13, p14, p15, p16, p17]

def gen_model():
    s = Solver()

    # For every piece, constrain the rotation to be 0, 1 or 2.
    for p in ps:
        r0, r1, r2 = p.rot
        s.add(Or(And(r0, Not(r1), Not(r2)),
                 And(Not(r0), r1, Not(r2)),
                 And(Not(r0), Not(r1), r2)))

    # For every piece constrain all its fields to the board depending on the rotation
    def constrain_to_board(field: tuple[int, int]):
        q, r = field
        return And(-RADIUS <= q, q <= RADIUS, -RADIUS <= r, r <= RADIUS,
                   -RADIUS <= q + r, q + r <= RADIUS)

    for p in ps:
        for rot in [0, 1, 2]:
            cs = []
            for f in p.fields(rot):
                cs.append(constrain_to_board(f))
            s.add(Implies(p.rot[rot], And(*cs)))

    # For every distinct pair of pieces, for every rotation of both pieces, constrain them to not overlap
    def does_overlap(field1: tuple[int, int], field2: tuple[int, int]):
        q1, r1 = field1
        q2, r2 = field2
        return And(q1 == q2, r1 == r2)

    def not_overlap_pieces(p1: VPiece, p2: VPiece):
        for rot1 in [0, 1, 2]:
            for rot2 in [0, 1, 2]:
                cs = []
                for f1 in p1.fields(rot1):
                    for f2 in p2.fields(rot2):
                        cs.append(does_overlap(f1, f2))
                s.add(Implies(And(p1.rot[rot1], p2.rot[rot2]), Not(Or(*cs))))

    for i in range(len(ps)):
        for j in range(i):
            pi, pj = ps[i], ps[j]
            not_overlap_pieces(pi, pj)

    return s

def visualize(model: ModelRef, ps: list[VPiece]):
    board = []
    for q in range(-RADIUS, RADIUS+1):
        for r in range(-RADIUS, RADIUS+1):
            if abs(q + r) <= 5:
                board.append((q, r))
    g = Game(board)
    
    for p in ps:
        gp = p.model(model)
        g.add_piece(gp)
        
    g.draw()

start = datetime.now()
s = gen_model()
print(f"Starting at {start}")
res = s.check()
delta = datetime.now() - start

print(res)
print(f"Took {delta}")
if res == sat:
    model = s.model()
    visualize(model, ps)
