"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line -- the funniest excuse for being late -- to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
The text is at most 120 characters, a single line, and original.
"""

import os

EXCUSE = "I got stuck behind a funeral procession, and it felt rude to overtake."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
