"""A scanline rasterizer and RGB PNG writer."""

from math import ceil, cos, hypot, sin, tau
from struct import pack
from zlib import compress, crc32


def rgb(value):
    return tuple(bytes.fromhex(value))


class Canvas:
    def __init__(self, width, height, color, scale=2):
        self.width = width * scale
        self.height = height * scale
        self.scale = scale
        self.pixels = bytearray(bytes(color) * self.width * self.height)

    def contours(self, contours, color):
        edges = {}
        end = 0
        for contour in contours:
            scaled = [(x * self.scale, y * self.scale) for x, y in contour]
            for (x0, y0), (x1, y1) in zip(scaled, scaled[1:] + scaled[:1]):
                if y0 == y1:
                    continue
                winding = 1
                if y0 > y1:
                    x0, x1, y0, y1 = x1, x0, y1, y0
                    winding = -1
                start = max(0, ceil(y0 - .5))
                stop = min(self.height, ceil(y1 - .5))
                if start < stop:
                    step = (x1 - x0) / (y1 - y0)
                    edge = (stop, x0 + (start + .5 - y0) * step, step, winding)
                    edges.setdefault(start, []).append(edge)
                    end = max(end, stop)
        if not edges:
            return
        active = []
        ink = bytes(color)
        for y in range(min(edges), end):
            active = [edge for edge in active if edge[0] > y]
            active.extend(edges.get(y, ()))
            crossings = sorted((x, direction) for _, x, _, direction in active)
            winding = 0
            offset = y * self.width * 3
            left = 0
            for x, direction in crossings:
                if winding == 0:
                    left = max(0, ceil(x - .5))
                winding += direction
                if winding == 0:
                    right = min(self.width, ceil(x - .5))
                    if right > left:
                        self.pixels[offset + 3 * left:offset + 3 * right] = ink * (right - left)
            active = [(stop, x + step, step, direction) for stop, x, step, direction in active]

    def poly(self, points, color):
        self.contours([points], color)

    def rect(self, x, y, w, h, color):
        scale = self.scale
        left, top = round(x * scale), round(y * scale)
        right, bottom = round((x + w) * scale), round((y + h) * scale)
        assert 0 <= left <= right <= self.width and 0 <= top <= bottom <= self.height
        row = bytes(color) * (right - left)
        for py in range(top, bottom):
            offset = (py * self.width + left) * 3
            self.pixels[offset:offset + len(row)] = row

    def line(self, x0, y0, x1, y1, width, color):
        length = hypot(x1 - x0, y1 - y0)
        if length:
            dx = (y0 - y1) * width / (2 * length)
            dy = (x1 - x0) * width / (2 * length)
            self.poly([(x0 + dx, y0 + dy), (x1 + dx, y1 + dy),
                       (x1 - dx, y1 - dy), (x0 - dx, y0 - dy)], color)

    def path(self, points, width, color):
        for a, b in zip(points, points[1:]):
            self.line(*a, *b, width, color)

    def oval(self, x, y, rx, ry, color):
        self.poly([(x + rx * cos(i * tau / 48), y + ry * sin(i * tau / 48))
                   for i in range(48)], color)

    def png(self):
        assert self.scale == 2
        width, height = self.width // 2, self.height // 2
        pitch = self.width * 3
        rows = bytearray()
        for y in range(0, self.height, 2):
            top = y * pitch
            bottom = top + pitch
            rows.append(1)  # PNG Sub filter, per RGB channel
            for channel in range(3):
                first = top + channel
                second = bottom + channel
                left = self.pixels[first:top + pitch:6]
                right = self.pixels[first + 3:top + pitch:6]
                lower_left = self.pixels[second:bottom + pitch:6]
                lower_right = self.pixels[second + 3:bottom + pitch:6]
                values = [(a + b + c + d + 2) // 4
                          for a, b, c, d in zip(left, right, lower_left, lower_right)]
                delta = bytes([values[0]] + [(b - a) & 255 for a, b in zip(values, values[1:])])
                if channel == 0:
                    filtered = bytearray(width * 3)
                filtered[channel::3] = delta
            rows.extend(filtered)

        def chunk(tag, data):
            return pack(">I", len(data)) + tag + data + pack(">I", crc32(tag + data))

        header = pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
        return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
                + chunk(b"IDAT", compress(rows, 9)) + chunk(b"IEND", b""))
