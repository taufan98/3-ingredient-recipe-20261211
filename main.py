#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Self-contained, deterministic, no network. Writes one line of text
(1-160 UTF-8 characters) to entry.txt in MAKEFUN_OUTPUT_DIR if set,
else /output, falling back to the current directory.
"""

import os

LINE = (
    "Boil 200g spaghetti 1 minute shy; brown 60g butter 3 minutes "
    "until amber and hazelnut-scented, toss pasta in it 60 seconds, "
    "shower 40g finely grated Parmesan."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    return os.path.join(out_dir, "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print("wrote", path, len(LINE) + 1, "characters")


if __name__ == "__main__":
    main()
