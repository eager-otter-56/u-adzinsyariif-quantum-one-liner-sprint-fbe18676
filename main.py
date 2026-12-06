"""Quantum One-Liner Sprint entry.

Writes one funny line about quantum physics (superposition /
measurement collapse, as a workplace scene) to entry.txt.
"""

import os

ENTRY = "My boss asked if the report was done, so I told him it's both finished and not started until he opens the file \u2014 he's been staring at his inbox like it's a loaded gun ever since."


def main():
    # Gate assertions: 1-280 chars, single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
