#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single one-line pitch that sells sunscreen to a vampire to
/output/entry.txt (gate: 1 to 199 characters).
"""

import os

# Gate: 1 to 199 characters; the line must actually pitch sunscreen
# to a vampire, not just joke about one.
LINE = ("One dab and you can do brunch in July without turning into "
        "a campfire \u2014 garlic-free, sparkle-safe, SPF 5000.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
