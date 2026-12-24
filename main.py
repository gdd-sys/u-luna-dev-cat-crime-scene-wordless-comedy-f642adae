#!/usr/bin/env python3
"""Write the cat-crime-scene entry image to /output/entry.png.

The picture ships beside this file as entry.png. Before copying it,
verify from its own bytes that it satisfies the competition gate:
a whole PNG, exactly 1024x1024 pixels, at most 1 MiB. Negative
cases prove the checks actually reject bad input.
"""
import hashlib
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_BYTES = 1_048_576  # 1 MiB gate cap
EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
# The exact artwork this entry ships; any byte-level change fails loudly
# instead of silently submitting a different picture.
EXPECTED_SHA256 = "ddbffc23a1758532119b3d44b0773749dec1fcc8e39ceb85e8c92f287941adb7"


def check(data):
    """Return (width, height, byte_count) or raise AssertionError."""
    assert data, "empty file"
    assert len(data) <= MAX_BYTES, f"{len(data)} bytes over the 1 MiB cap"
    assert data[:8] == PNG_SIGNATURE, "missing PNG signature"
    assert len(data) > 24, "truncated PNG: no room for IHDR"
    assert data[12:16] == b"IHDR", "first chunk is not IHDR"
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == EXPECTED_SIZE, (
        f"expected {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}, got {width}x{height}"
    )
    assert data[-12:] == b"\x00\x00\x00\x00IEND\xaeB`\x82", "missing IEND: not a whole PNG"
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SHA256, f"sha256 {digest} != pinned {EXPECTED_SHA256}"
    return width, height, len(data)


def negative_cases(good):
    """Each corrupted variant must be rejected by check()."""
    wrong_dims = good[:16] + struct.pack(">II", 512, 512) + good[24:]
    flipped = good[:100] + bytes([good[100] ^ 0xFF]) + good[101:]
    samples = [
        b"",
        b"not a png at all, just some text padding....",
        good[:20],                      # truncated before IHDR ends
        good[:-12],                     # whole header, IEND cut off
        wrong_dims,                     # valid PNG header, wrong size
        flipped,                        # right shape, wrong artwork (sha)
        good + b"\x00" * MAX_BYTES,     # over the size cap
    ]
    for sample in samples:
        try:
            check(sample)
        except AssertionError:
            continue
        raise SystemExit("negative case unexpectedly passed check()")


def main():
    with open(os.path.join(HERE, "entry.png"), "rb") as f:
        data = f.read()
    width, height, count = check(data)
    negative_cases(data)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(data)

    with open(out_path, "rb") as f:
        written = f.read()
    assert written == data, "read-back mismatch after writing output"
    check(written)
    print(f"entry.png written to {out_path}: {width}x{height}, {count} bytes")


if __name__ == "__main__":
    main()
