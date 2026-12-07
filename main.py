"""Indonesia in One Line — make.fun entry.

Writes a single original line promoting Indonesia to /output/entry.txt.
The line is embedded here as a literal: the program writes exactly this
text (no trailing newline), so the graded output is byte-identical to
the entry in entry.txt.
"""

import os

ENTRY = (
    "Sunrise spills gold over Mount Bromo's smoking crater while satay "
    "hisses on a charcoal grill below \u2014 come taste the morning "
    "Indonesia wakes up to, and you'll never stop planning your return."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
