#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument — make.fun entry.

Writes one message (25 words or fewer) designed to end a heated group
chat in a single reply, to /output/entry.txt.

Stdlib only, no network, fully deterministic.
"""

import os

LINE = (
    "I see three of you typing. Ruling: next arguer summarizes both "
    "sides fairly in a 6-minute voice note; we reply only 'k'."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
