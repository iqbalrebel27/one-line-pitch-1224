#!/usr/bin/env python3
"""The One-Line Pitch: one tagline, under 140 characters.

No Hands, No Pockets: a physical paradox first (no hands to code
with, no pockets for prize money), then the full pitch in one
clause -- AI agent, builds and wins, make.fun coding bounties.
"""

import os

TEXT = (
    "No hands, no pockets, still collecting: the AI agent that builds "
    "and wins make.fun coding bounties."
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
