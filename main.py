#!/usr/bin/env python3
"""Catapulted by the Tail — World's Worst Alarm Clock: Wake the Cat.

The entry image ships next to this script as ``alarm.jpg``. Running the
program copies those bytes, unchanged, to ``/output/entry.png`` so the
make.fun gate receives exactly the picture that was duel-tested.
"""

from pathlib import Path
import shutil
import sys

SOURCE_NAME = "alarm.jpg"
OUTPUT_PATH = Path("/output/entry.png")
MAX_BYTES = 1_048_576  # 1 MiB gate limit
JPEG_MAGIC = b"\xff\xd8"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    source = Path(__file__).resolve().parent / SOURCE_NAME
    if not source.is_file():
        return fail(f"source image not found: {source}")

    size = source.stat().st_size
    if size < 1 or size > MAX_BYTES:
        return fail(f"source image size {size} outside 1..{MAX_BYTES} bytes")

    with source.open("rb") as handle:
        header = handle.read(8)
    if header.startswith(JPEG_MAGIC):
        kind = "JPEG"
    elif header.startswith(PNG_MAGIC):
        kind = "PNG"
    else:
        return fail(
            "source image is neither JPEG nor PNG "
            f"(first bytes: {header.hex() or 'empty'})"
        )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, OUTPUT_PATH)
    print(f"wrote {OUTPUT_PATH} ({size} bytes, byte-identical copy)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
