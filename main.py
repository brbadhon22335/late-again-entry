"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes one excuse for being late to work to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt). The excuse must be 1-159 characters.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 my smart lock updated overnight and spent the "
    "morning asking me to prove I live here before it would let me out."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = LINE.strip()
    if "\n" in text or "\r" in text:
        print("gate failed: entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 159) or not text.strip():
        print(
            f"gate failed: entry is {len(text)} characters",
            file=sys.stderr,
        )
        return 1

    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

    # Read-back round-trip check: what we wrote must be exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text + "\n":
        print("round-trip check failed", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
