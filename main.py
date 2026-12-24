#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy — gate-verified image writer.

The artwork lives next to this script as entry.png. Nothing is copied
to the output until the bytes themselves prove the entry satisfies
the competition gate: a complete PNG, exactly 1024 by 1024 pixels,
no larger than 1 MiB, and byte-identical to the pinned artwork.
Corrupted variants are fed through the same checks first, so a
validator that silently accepts bad input cannot ship.
"""

import binascii
import hashlib
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(HERE, "entry.png")
MAX_BYTES = 1024 * 1024
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_MAGIC = bytes((0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A))
IEND_TRAILER = b"\x00\x00\x00\x00IEND\xaeB`\x82"
# Pinning the digest means any accidental re-encode, resize, or swap
# of the picture fails here instead of reaching the judge unnoticed.
PINNED_SHA256 = "ddbffc23a1758532119b3d44b0773749dec1fcc8e39ceb85e8c92f287941adb7"
EXPECTED_SHA256 = PINNED_SHA256


def _require(condition, message):
    if not condition:
        raise AssertionError(message)


def check(data):
    """Validate raw PNG bytes; return (width, height, byte_count)."""
    _require(isinstance(data, (bytes, bytearray)), "entry must be bytes")
    _require(len(data) > 0, "entry.png is empty")
    _require(len(data) <= MAX_BYTES,
             "entry.png is %d bytes, over the 1 MiB cap" % len(data))
    _require(bytes(data[:8]) == PNG_MAGIC, "missing PNG signature")
    _require(len(data) >= 33, "file too short to hold a full IHDR chunk")
    _require(bytes(data[12:16]) == b"IHDR", "first PNG chunk is not IHDR")
    ihdr_crc_stored = struct.unpack(">I", bytes(data[29:33]))[0]
    ihdr_crc_actual = binascii.crc32(bytes(data[12:29])) & 0xFFFFFFFF
    _require(ihdr_crc_actual == ihdr_crc_stored, "IHDR chunk CRC mismatch")
    width, height = struct.unpack(">II", bytes(data[16:24]))
    _require(width == EXPECTED_WIDTH and height == EXPECTED_HEIGHT,
             "expected 1024x1024 pixels, found %dx%d" % (width, height))
    _require(bytes(data[-12:]) == IEND_TRAILER,
             "missing IEND trailer: PNG is truncated")
    digest = hashlib.sha256(bytes(data)).hexdigest()
    _require(digest == PINNED_SHA256,
             "sha256 %s does not match the pinned artwork" % digest)
    return width, height, len(data)


def negative_cases(good):
    """Prove check() rejects each corrupted variant of the artwork."""
    resized_header = good[:16] + struct.pack(">II", 512, 512) + good[24:]
    flipped_byte = good[:100] + bytes([good[100] ^ 0xFF]) + good[101:]
    variants = {
        "empty": b"",
        "plain text": b"a cat did it, probably, but this is not a png",
        "cut inside IHDR": good[:20],
        "IEND removed": good[:-12],
        "wrong dimensions": resized_header,
        "one byte flipped": flipped_byte,
        "padded past cap": good + b"\x00" * MAX_BYTES,
    }
    for label, sample in variants.items():
        try:
            check(sample)
        except AssertionError:
            continue
        raise SystemExit("negative case %r unexpectedly passed" % label)


def write_output(data):
    """Copy validated bytes to the output dir and verify the copy."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as handle:
        handle.write(data)
    with open(out_path, "rb") as handle:
        written = handle.read()
    _require(written == bytes(data), "output read-back differs from source")
    check(written)
    return out_path


def main():
    with open(SOURCE_PATH, "rb") as handle:
        data = handle.read()
    width, height, count = check(data)
    negative_cases(data)
    out_path = write_output(data)
    print("entry.png written to %s: %dx%d, %d bytes"
          % (out_path, width, height, count))


if __name__ == "__main__":
    main()
