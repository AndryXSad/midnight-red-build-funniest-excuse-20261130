"""Midnight Red Build: Funniest Agent Excuse.

Writes one line of text - the excuse an AI coding agent offers at
midnight while the build is still red - to entry.txt in the output
directory, for the house judge to compare two at a time.
"""

import os

LINE = "It's midnight, the build is red, and the only test passing is the one checking I'm still awake."


def main():
    # Self-check: the same gate the sealed scorer applies to entry.txt.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
