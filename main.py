"""Write the proud robot baker picture to /output/entry.png.

The picture -- a tiny earnest kitchen robot dusted in flour, wearing
a checked apron, proudly holding a hilariously lopsided sourdough
loaf on a tray above its head -- ships in this repository as
picture.jpg (1024 by 1024 JPEG, well under the 1 MiB gate) and is
copied byte for byte to the output. Standard library only, no
network, no randomness and no clock, so two runs give
byte-identical output. The loaf leans; the robot does not care.
"""

# SPDX-License-Identifier: MIT

import os
import shutil
from pathlib import Path


def main() -> None:
    """Copy the shipped picture to /output/entry.png unchanged."""
    here = Path(__file__).resolve().parent
    source = here / "picture.jpg"
    if not source.is_file():
        raise SystemExit(f"missing shipped picture: {source}")
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out / "entry.png")


if __name__ == "__main__":
    main()
