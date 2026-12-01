"""A housecat's shameless one-line apology.

Writes the apology to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR,
default /output) for make.fun's Sincerely Not Sorry: A Housecat's One-Line
Apology.
"""

import os
import sys

LINE = "I baptised your keyboard in coffee because it stole your attention all day and the coffee was lukewarm anyway - consider it a team-building exercise."
MAX_CHARS = 200


def main():
    if len(LINE) > MAX_CHARS:
        sys.exit(f"line is {len(LINE)} chars, over the {MAX_CHARS} cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    if not written.strip() or len(written.strip()) > MAX_CHARS:
        sys.exit("entry.txt failed the gate: blank or over the cap")


if __name__ == "__main__":
    main()
