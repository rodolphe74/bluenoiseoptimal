#!/usr/bin/env python3
import argparse
import math
import re
import struct
import sys
import zlib
from pathlib import Path

NUMBER_RE = re.compile(r"(?<![\w.])[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?(?![\w.])")
COUNT_RE = re.compile(r"^\d+$")


def read_dat(path):
    points = []
    expected_count = None
    with path.open("r", encoding="utf-8-sig") as handle:
        for line_number, raw_line in enumerate(handle, 1):
            line = raw_line.split("#", 1)[0].strip()
            if not line:
                continue
            values = NUMBER_RE.findall(line)
            if not values:
                continue
            if expected_count is None and not points and len(values) == 1 and COUNT_RE.fullmatch(values[0]):
                expected_count = int(values[0])
                continue
            if len(values) != 2:
                raise ValueError(f"line {line_number}: expected two coordinates")
            points.append((float(values[0]), float(values[1])))
    if expected_count is not None and expected_count != len(points):
        raise ValueError(f"expected {expected_count} points, found {len(points)}")
    if not points:
        raise ValueError("no points found")
    return points


def circle_offsets(size):
    radius = size / 2.0
    limit = int(math.ceil(radius))
    offsets = []
    for dy in range(-limit, limit + 1):
        for dx in range(-limit, limit + 1):
            if dx * dx + dy * dy <= radius * radius:
                offsets.append((dx, dy))
    return offsets or [(0, 0)]


def render(points, width, height, margin, size):
    pixels = bytearray(b"\xff") * (width * height * 3)
    min_x = min(point[0] for point in points)
    max_x = max(point[0] for point in points)
    min_y = min(point[1] for point in points)
    max_y = max(point[1] for point in points)
    span_x = max_x - min_x
    span_y = max_y - min_y
    available_width = width * (1.0 - 2.0 * margin)
    available_height = height * (1.0 - 2.0 * margin)
    scales = []
    if span_x > 0.0:
        scales.append(available_width / span_x)
    if span_y > 0.0:
        scales.append(available_height / span_y)
    scale = min(scales) if scales else 1.0
    used_width = span_x * scale
    used_height = span_y * scale
    offset_x = (width - used_width) / 2.0
    offset_y = (height - used_height) / 2.0
    offsets = circle_offsets(size)
    for x, y in points:
        center_x = int(round(offset_x + (x - min_x) * scale))
        center_y = int(round(offset_y + (max_y - y) * scale))
        for dx, dy in offsets:
            pixel_x = center_x + dx
            pixel_y = center_y + dy
            if 0 <= pixel_x < width and 0 <= pixel_y < height:
                index = (pixel_y * width + pixel_x) * 3
                pixels[index:index + 3] = b"\x00\x00\x00"
    return pixels


def png_chunk(kind, payload):
    checksum = zlib.crc32(kind + payload) & 0xFFFFFFFF
    return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", checksum)


def write_png(path, width, height, pixels):
    stride = width * 3
    raw = bytearray()
    for row in range(height):
        raw.append(0)
        raw.extend(pixels[row * stride:(row + 1) * stride])
    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    data = b"\x89PNG\r\n\x1a\n"
    data += png_chunk(b"IHDR", header)
    data += png_chunk(b"IDAT", zlib.compress(bytes(raw), 6))
    data += png_chunk(b"IEND", b"")
    path.write_bytes(data)


def parse_args():
    parser = argparse.ArgumentParser(description="Convert a DAT point file to a PNG image.")
    parser.add_argument("input", type=Path, help="input DAT file")
    parser.add_argument("output", type=Path, help="output PNG file")
    parser.add_argument("-s", "--size", type=float, default=3.0, help="point diameter in pixels (default: 3)")
    parser.add_argument("--width", type=int, default=1024, help="image width in pixels (default: 1024)")
    parser.add_argument("--height", type=int, default=1024, help="image height in pixels (default: 1024)")
    parser.add_argument("--margin", type=float, default=0.05, help="margin fraction on each side (default: 0.05)")
    args = parser.parse_args()
    if args.size <= 0.0:
        parser.error("--size must be greater than zero")
    if args.width <= 0 or args.height <= 0:
        parser.error("--width and --height must be greater than zero")
    if not 0.0 <= args.margin < 0.5:
        parser.error("--margin must be between 0 and 0.5")
    return args


def main():
    args = parse_args()
    try:
        points = read_dat(args.input)
        pixels = render(points, args.width, args.height, args.margin, args.size)
        write_png(args.output, args.width, args.height, pixels)
    except (OSError, ValueError) as error:
        print(f"dat2png: error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
