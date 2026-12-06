#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes one roast line (<=180 chars) to /output/entry.txt: a brutally
honest, funny one-liner about a messy codebase, naming a specific flaw.
"""

import os

ENTRY = (
    "My codebase imports utils2 to apologize for utils, which imports "
    "utils3, and the only comment in the whole repo just says 'sorry'."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
