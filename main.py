# SPDX-License-Identifier: MIT
"""Gravy on His Chin - make.fun image entry.

The guilty dog, caught red-pawed at Christmas. This script copies the
bundled entry.jpg image asset to the make.fun output directory as
entry.png, after verifying its magic bytes and size.
"""

import os
import shutil
import sys
from pathlib import Path

MAX_SIZE = 1024 * 1024  # 1 MiB
JPEG_MAGIC = b"\xff\xd8\xff"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.jpg"
    if not source.is_file():
        print(f"missing image asset: {source}", file=sys.stderr)
        return 1

    data = source.read_bytes()
    if not data:
        print("entry.jpg is empty", file=sys.stderr)
        return 1
    if not (data.startswith(JPEG_MAGIC) or data.startswith(PNG_MAGIC)):
        print("entry.jpg is neither JPEG nor PNG (bad magic bytes)", file=sys.stderr)
        return 1
    if len(data) > MAX_SIZE:
        print(f"entry.jpg is {len(data)} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
