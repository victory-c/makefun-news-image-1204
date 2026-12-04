"""Original editorial spot illustrations."""

from math import sin
from random import Random

from raster import rgb

SEA = rgb("152c34")
FOAM = rgb("8ab5b1")
CREAM = rgb("f4e8cc")
RUST = rgb("e39568")
SHADOW = rgb("37565b")


def tanker(c, x, y):
    """Schematic tanker on a dark sea, with an inset horizon."""
    rng = Random(1204)
    c.oval(x + 198, y + 82, 52, 52, RUST)
    for h in range(37, 130, 6):
        chord = (52 ** 2 - (h - 82) ** 2) ** .5
        c.line(x + 198 - chord, y + h, x + 198 + chord, y + h, 1.4, SEA)

    for row in range(14):
        yy = y + 129 + 8 * row
        for start in range(4 + (row % 2) * 13, 282, 34):
            length = rng.randint(9, 25)
            wave = [((x + start + t), yy + sin((start + t) / 17 + row) * 2)
                    for t in (0, length / 2, length)]
            c.path(wave, 1.2, FOAM if row % 3 == 0 else SHADOW)

    def shape(vertices, color):
        c.poly([(x + a, y + b) for a, b in vertices], color)

    shape([(24, 144), (261, 144), (284, 132), (277, 149),
           (255, 168), (54, 168), (38, 161)], CREAM)
    shape([(38, 157), (270, 157), (255, 168), (54, 168), (44, 165)], RUST)
    c.rect(x + 38, y + 139, 223, 5, FOAM)
    c.rect(x + 59, y + 111, 50, 28, CREAM)
    c.rect(x + 53, y + 107, 61, 8, CREAM)
    c.rect(x + 67, y + 99, 13, 8, RUST)
    c.line(x + 89, y + 107, x + 89, y + 78, 2, CREAM)
    c.line(x + 78, y + 85, x + 101, y + 85, 2, CREAM)
    for bx in range(63, 104, 9):
        c.rect(x + bx, y + 118, 5, 4, SEA)
    for bx in (120, 157, 194, 231):
        c.rect(x + bx, y + 132, 29, 7, RUST)
        c.line(x + bx + 14, y + 132, x + bx + 14, y + 124, 2, CREAM)
    c.line(x + 248, y + 132, x + 248, y + 107, 2, CREAM)
    c.line(x + 248, y + 113, x + 268, y + 134, 1, FOAM)
    for bx in (56, 85, 114, 143, 172, 201, 230):
        c.line(x + bx, y + 150, x + bx + 17, y + 150, 1, SHADOW)


def spot(c, name, x, y, ground, ink):
    def polygon(points, color=ink):
        c.poly([(x + a, y + b) for a, b in points], color)

    def path(points, width=2, color=ink):
        c.path([(x + a, y + b) for a, b in points], width, color)

    def box(a, b, w, h, color=ink):
        c.rect(x + a, y + b, w, h, color)

    c.oval(x + 34, y + 34, 34, 34, ground)
    if name == "tent":
        polygon([(9, 45), (29, 18), (44, 18), (59, 45)])
        polygon([(17, 45), (29, 26), (40, 45)], ground)
        for row in (49, 55):
            path([(11, row), (21, row - 2), (31, row), (41, row - 2),
                  (51, row), (57, row - 1)], 1.6)
        path([(48, 13), (44, 19)], 1.6)
        path([(57, 18), (53, 24)], 1.6)
    elif name == "train":
        polygon([(10, 40), (10, 25), (16, 19), (46, 19),
                 (51, 22), (59, 33), (59, 42), (54, 46), (16, 46), (10, 43)])
        box(16, 25, 10, 7, ground)
        box(29, 25, 10, 7, ground)
        polygon([(44, 25), (48, 25), (54, 32), (44, 32)], ground)
        path([(12, 39), (56, 39)], 1.6, ground)
        path([(9, 51), (59, 51)])
    elif name in ("parliament", "summit"):
        if name == "parliament":
            polygon([(10, 27), (34, 14), (58, 27)])
            for bx in (16, 27, 38, 49):
                box(bx, 30, 4, 17)
            box(12, 49, 44, 4)
        else:
            for bx, by in ((22, 19), (46, 19), (14, 33), (54, 33), (34, 51)):
                c.oval(x + bx, y + by, 4, 4, ink)
            c.oval(x + 34, y + 33, 13, 9, ink)
    elif name == "jobs":
        path([(13, 19), (13, 51), (56, 51)], 1.8)
        path([(17, 26), (28, 21), (37, 32), (45, 29), (54, 42)], 3)
        path([(46, 41), (54, 42), (55, 34)], 2)
    elif name == "city":
        box(11, 35, 13, 17)
        box(27, 24, 13, 28)
        box(43, 31, 13, 21)
        path([(28, 16), (40, 11), (52, 13)], 2)
        path([(47, 9), (52, 13), (46, 17)], 2)
        for bx, by in ((15, 40), (31, 29), (31, 37), (47, 36), (47, 43)):
            box(bx, by, 4, 3, ground)
