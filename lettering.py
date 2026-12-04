"""Read the simple TrueType outlines used by the edition."""

from functools import lru_cache
from math import ceil, hypot
from struct import unpack_from


class Font:
    def __init__(self, path):
        self.data = path.read_bytes()
        self.tables = {}
        for index in range(self.read("H", 4)[0]):
            tag, _, offset, _ = self.read("4sIII", 12 + index * 16)
            self.tables[tag] = offset
        head = self.tables[b"head"]
        self.units = self.read("H", head + 18)[0]
        self.long_locations = self.read("h", head + 50)[0]
        self.metric_count = self.read("H", self.tables[b"hhea"] + 34)[0]
        cmap = self.tables[b"cmap"]
        for index in range(self.read("H", cmap + 2)[0]):
            platform, encoding, offset = self.read("HHI", cmap + 4 + index * 8)
            if (platform, encoding) == (3, 1):
                self.mapping = cmap + offset
                break
        assert self.read("H", self.mapping)[0] == 4

    def read(self, pattern, offset):
        return unpack_from(">" + pattern, self.data, offset)

    @lru_cache(maxsize=None)
    def glyph(self, character):
        code = ord(character)
        count = self.read("H", self.mapping + 6)[0] // 2
        ends = self.mapping + 14
        for index in range(count):
            end = self.read("H", ends + index * 2)[0]
            if code <= end:
                start = self.read("H", ends + 2 * (count + index + 1))[0]
                assert code >= start, character
                delta = self.read("h", ends + 2 * (2 * count + index + 1))[0]
                address = ends + 2 * (3 * count + index + 1)
                distance = self.read("H", address)[0]
                if distance:
                    code = self.read("H", address + distance + 2 * (code - start))[0]
                return (code + delta) & 65535
        raise ValueError(character)

    def advance(self, glyph):
        offset = self.tables[b"hmtx"] + 4 * min(glyph, self.metric_count - 1)
        return self.read("H", offset)[0]

    @lru_cache(maxsize=None)
    def outlines(self, glyph):
        location = self.tables[b"loca"]
        if self.long_locations:
            start, end = self.read("II", location + 4 * glyph)
        else:
            start, end = (2 * value for value in self.read("HH", location + 2 * glyph))
        if start == end:
            return ()
        offset = self.tables[b"glyf"] + start
        count = self.read("h", offset)[0]
        assert count > 0, "The selected text requires a compound glyph"
        ends = self.read("H" * count, offset + 10)
        offset += 10 + 2 * count
        offset += 2 + self.read("H", offset)[0]
        flags = []
        while len(flags) <= ends[-1]:
            flag = self.data[offset]
            offset += 1
            repeat = 1
            if flag & 8:
                repeat += self.data[offset]
                offset += 1
            flags.extend([flag] * repeat)

        axes = []
        for short, same in ((2, 16), (4, 32)):
            values = []
            value = 0
            for flag in flags:
                if flag & short:
                    value += self.data[offset] * (1 if flag & same else -1)
                    offset += 1
                elif not flag & same:
                    value += self.read("h", offset)[0]
                    offset += 2
                values.append(value)
            axes.append(values)

        points = list(zip(*axes, (flag & 1 for flag in flags)))
        starts = (0,) + tuple(end + 1 for end in ends)
        return [points[a:b] for a, b in zip(starts, starts[1:])]

    def width(self, text, size, spacing=0):
        advance = sum(self.advance(self.glyph(letter)) for letter in text)
        return advance * size / self.units + max(0, len(text) - 1) * spacing

    def draw(self, canvas, text, x, baseline, size, color, spacing=0):
        scale = size / self.units
        for letter in text:
            glyph = self.glyph(letter)
            contours = []
            for outline in self.outlines(glyph):
                points = [(x + px * scale, baseline - py * scale, on)
                          for px, py, on in outline]
                expanded = []
                for point, following in zip(points, points[1:] + points[:1]):
                    expanded.append(point)
                    if not (point[2] or following[2]):
                        expanded.append(((point[0] + following[0]) / 2,
                                         (point[1] + following[1]) / 2, 1))
                contour = []
                for index, (px, py, on) in enumerate(expanded):
                    if on:
                        contour.append((px, py))
                        continue
                    ax, ay, _ = expanded[index - 1]
                    bx, by, _ = expanded[(index + 1) % len(expanded)]
                    length = hypot(ax - px, ay - py) + hypot(bx - px, by - py)
                    steps = max(2, ceil(length / 3))
                    for step in range(1, steps):
                        t = step / steps
                        u = 1 - t
                        contour.append((u*u*ax + 2*u*t*px + t*t*bx,
                                        u*u*ay + 2*u*t*py + t*t*by))
                contours.append(contour)
            canvas.contours(contours, color)
            x += self.advance(glyph) * scale + spacing
