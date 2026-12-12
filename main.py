#!/usr/bin/env python3
"""The Robots Moved In: one-line joke entry.

Writes a single-line joke about a smart-home gadget quietly taking
over everyday life to entry.txt in the output directory.
"""

import os
from pathlib import Path

JOKE = (
    "I pay the mortgage, but my smart lock changed the code, "
    "so now I knock and pay it in batteries like rent."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
