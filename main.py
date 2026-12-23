#!/usr/bin/env python3
"""What your empty mug texts you at 3pm, at most 160 characters.

Empty since 9:14, and at 3pm the ceiling starts dripping into the
mug. Three beats: the timestamp proves it is the mug texting, the
rising drip count is the twist still happening, and the refill plea
lands before the mug gets promoted to bucket.
"""

import os

TEXT = (
    "3pm, your mug, empty since 9:14, and the ceiling just started "
    "dripping into me. 47 drops so far. refill me with coffee before "
    "i get promoted to bucket"
)

# Hard gate: one line, 160 characters max, lowercase texting voice.
if len(TEXT) > 160 or "\n" in TEXT or TEXT != TEXT.lower():
    raise SystemExit(f"text breaks the rules: {len(TEXT)} chars")


def output_paths():
    paths = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        paths.append(os.path.join(out_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    paths.append("entry.txt")
    return paths


def main():
    seen = set()
    for path in output_paths():
        if path in seen:
            continue
        seen.add(path)
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(TEXT + "\n")
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
