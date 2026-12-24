#!/usr/bin/env python3
"""What your empty mug texts you at 3pm, at most 160 characters.

Empty since 8:47, and at 3pm Omar tapes a "water off 3:20" sign on
the kitchen door. Three beats: the timestamp proves it is the mug
texting, the queue of six coworkers at the kettle is the twist
still happening, and the refill plea is a race against the shutoff.
"""

import os

TEXT = (
    "3pm, your mug, empty since 8:47, and omar taped 'water off "
    "3:20' on the kitchen. six coworkers already queue at the "
    "kettle. refill me with coffee first"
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
