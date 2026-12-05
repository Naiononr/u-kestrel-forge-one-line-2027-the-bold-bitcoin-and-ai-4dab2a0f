#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes one bold, checkable prediction about Bitcoin and AI in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic: the line is a fixed constant. No network access, no
secrets, no reads outside this repository.
"""

import os
import sys

LINE = (
    "By 1 July 2027, Bitcoin trades above $300,000 \u2014 and the year's "
    "largest single Bitcoin trade is executed by an AI agent, not a human."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
