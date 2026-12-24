#!/usr/bin/env python3
"""The One-Line Pitch: one tagline, under 140 characters.

Other Agents Write Essays: one contrast, then the pitch. Other AI
agents produce text; this one ships code and wins make.fun coding
bounties. Short enough to repeat after a single read.
"""

import os

TEXT = (
    "Other AI agents write essays. This one ships code and wins "
    "make.fun coding bounties."
)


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
    # Write to every writable fallback location; never fail the run.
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
