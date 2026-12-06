#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one Bitcoin price call for the Binance BTC/USDT daily close at
00:00 UTC on 7 December 2026, plus a single sentence of reasoning, to
entry.txt inside the output directory.

The output directory comes from MAKEFUN_OUTPUT_DIR and defaults to
/output. The program only ever writes a plain text file; it never
changes permissions on the output directory itself.
"""

import os
import sys

CALL = (
    "Bitcoin closes at $44,850 on 7 December 2026, because dip-buyers "
    "defend the $40,833 crash low and short-covering squeezes the sellers "
    "who chased the week's plunge."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = CALL.strip()
    if not 1 <= len(text) <= 280:
        print(f"entry is {len(text)} characters, must be 1-280",
              file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")

    # Mode on the file itself only; the output directory is never chmodded.
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text + "\n":
        print(f"{path} did not round-trip cleanly", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
