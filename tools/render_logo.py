"""Render the editable pixel grid SVG to the deliverable PNGs (stdlib only)."""

from pathlib import Path
import struct
import xml.etree.ElementTree as ET
import zlib


ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / "artifacts/pepe-run-logo.svg"
SIZE = 128
SCALE = 4
BACKGROUND = (5, 9, 7)
GOLD = (254, 207, 25)


def pixels_from_master():
    pixels = [[BACKGROUND for _ in range(SIZE)] for _ in range(SIZE)]
    root = ET.parse(MASTER).getroot()
    for element in root.iter():
        if element.tag.rsplit("}", 1)[-1] != "rect":
            continue
        x = int(element.attrib["x"])
        y = int(element.attrib["y"])
        width = int(element.attrib["width"])
        height = int(element.attrib["height"])
        color = bytes.fromhex(element.attrib["fill"].lstrip("#"))
        if not (0 <= x < SIZE and 0 <= y < SIZE and x + width <= SIZE and y + height <= SIZE):
            raise ValueError("SVG rectangle outside pixel grid")
        for row in range(y, y + height):
            pixels[row][x:x + width] = [tuple(color)] * width
    return pixels


def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))


def write_png(path, rows, channels):
    height = len(rows)
    width = len(rows[0]) // channels
    if any(len(row) != width * channels for row in rows):
        raise ValueError("Inconsistent PNG row size")
    raw = b"".join(b"\0" + row for row in rows)
    header = struct.pack(">IIBBBBB", width, height, 8, 2 if channels == 3 else 6, 0, 0, 0)
    path.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", header)
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )


def main():
    pixels = pixels_from_master()
    logo_rows = []
    for row in pixels:
        expanded = bytes(channel for pixel in row for _ in range(SCALE) for channel in pixel)
        logo_rows.extend([expanded] * SCALE)
    write_png(ROOT / "artifacts/pepe-run-logo.png", logo_rows, 3)

    # A true circular crop of the frog from the same master, zoomed for 32px use.
    preview_rows = []
    for y in range(32):
        row = bytearray()
        for x in range(32):
            distance_squared = (x - 15.5) ** 2 + (y - 15.5) ** 2
            if distance_squared > 15.6 ** 2:
                row.extend((0, 0, 0, 0))
            elif distance_squared >= 14.3 ** 2:
                row.extend((*GOLD, 255))
            else:
                # Crop x=24..120, y=0..96 from the 128px master.
                row.extend((*pixels[1 + 3 * y][25 + 3 * x], 255))
        preview_rows.append(bytes(row))
    write_png(ROOT / "artifacts/pepe-run-preview-32.png", preview_rows, 4)


if __name__ == "__main__":
    main()
