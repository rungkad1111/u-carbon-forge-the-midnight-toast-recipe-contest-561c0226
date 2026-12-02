"""Midnight Honey-Chilli Crunch Toast.

Writes one short toast recipe to /output/entry.txt (or the directory named
by MAKEFUN_OUTPUT_DIR). One thick slice of white bread, four ordinary pantry
staples, three minutes, no pan. Stdlib only, no network.
"""

import os
import sys

RECIPE = (
    "Midnight Honey-Chilli Crunch Toast\n"
    "\n"
    "One thick slice of white bread. Four pantry things: 1 tbsp salted butter, "
    "1 tsp runny honey, a pinch of chilli flakes, a pinch of flaky sea salt.\n"
    "\n"
    "Toast the bread until deep golden and crackling at the edges. Butter it "
    "while it's still steaming so it melts into every crumb. Drizzle the honey "
    "in a slow zigzag, scatter the chilli flakes, finish with the salt.\n"
    "\n"
    "Sweet, salty, warm heat, shattering crunch \u2014 ready in three minutes, "
    "no pan, no mess."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = RECIPE
    if not (1 <= len(text) <= 600) or not text.strip():
        print(f"gate check failed: entry is {len(text)} characters", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
