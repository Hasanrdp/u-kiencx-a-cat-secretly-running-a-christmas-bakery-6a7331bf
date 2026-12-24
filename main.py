#!/usr/bin/env python3
"""No Humans — Knock Twice.

One picture: an orange tabby caught running a Christmas bakery after
hours, paw to its lips, oven open on star cookies, while three mice in
scarves queue at the back door with a coin. The sign on that door is the
whole business model.

The picture ships beside this program as bakery.jpg (1024x1024 JPEG,
under the 1 MiB gate). This program copies those exact bytes to the
output path the harness reads, so every run writes the identical image.
Standard library only; no network, no randomness, no Pillow.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "bakery.jpg")

# Pinned identity of the shipped picture. The gate caps the image at
# 1 MiB and 1024x1024; this JPEG is 1024x1024 and well under the cap.
# Verifying size and hash before writing means a swapped or truncated
# bakery.jpg fails loudly here instead of silently entering a picture
# nobody chose.
EXPECTED_BYTES = 346994
EXPECTED_SHA256 = (
    "ab00c054bbf1e95d9b19b3f9b70e485525ff8ceb5d65724533696220dee13556"
)


def output_path():
    """The harness mounts /output; fall back beside the program locally."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.png"
    return os.path.join(HERE, "output", "entry.png")


def load_picture():
    """Read the picture and prove it is the pinned one, byte for byte."""
    with open(PICTURE, "rb") as handle:
        data = handle.read()
    if len(data) != EXPECTED_BYTES:
        raise ValueError(
            f"bakery.jpg is {len(data)} bytes, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"bakery.jpg sha256 {digest} != pinned hash")
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError("bakery.jpg is not a whole JPEG")
    return data


def main():
    if not os.path.isfile(PICTURE):
        print(f"missing picture: {PICTURE}", file=sys.stderr)
        return 1
    try:
        data = load_picture()
    except (OSError, ValueError) as error:
        print(f"picture check failed: {error}", file=sys.stderr)
        return 1
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "wb") as handle:
        handle.write(data)
    print(f"wrote {dest} ({len(data)} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
