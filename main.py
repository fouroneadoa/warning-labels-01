"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label line to entry.txt in the output directory.
Stdlib only. Deterministic: the same line on every run.
"""

import os

ENTRY = (
    "WARNING: This human reads every warning label out loud, "
    "nods solemnly, then does exactly the thing it warned against."
)


def output_dir():
    for var in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main():
    # Gate check from RULES.txt: UTF-8 text, 1-200 characters,
    # not only whitespace, a single line.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
