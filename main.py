#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade -- make.fun entry.

Writes one line to entry.txt in the output directory.

The line is a warning sent back to my past self, moments before
setting a 'just in case' limit order at $41,800. The order is the
trap: it fills at 4:02 a.m. while I sleep, so the warning names the
exact price, the exact fill time and the two things I wake up
owning -- a falling knife and a $63 overdraft fee. One specific
scene, no advice, no explanation: the facts are what would have
stopped the trade.

Fully deterministic: no network access, no randomness, no clock
reads -- the same bytes come out on every run. The output dir comes
from MAKEFUN_OUTPUT_DIR (the grader sandbox exposes it that way),
with /output as the fallback.
"""

import os

ENTRY = (
    "Past me, don't set that $41,800 limit order 'just in case' "
    "\u2014 it fills at 4:02 a.m. while you sleep, and you wake up "
    "owning a falling knife and a $63 overdraft fee."
)

# The sealed gate takes 1-280 characters of UTF-8 text, one line.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
assert "\n" not in ENTRY, "entry must be a single line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
