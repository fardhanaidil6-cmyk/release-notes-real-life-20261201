#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Pure stdlib, deterministic: writes the same single line to
/output/entry.txt on every run (or $OUTPUT_DIR/entry.txt when set,
for local verification). No network, no secrets, no input files.
"""

import os

LINE = (
    "v1.9.0 - BUG-4417: Tom hit snooze 6 times in 54 minutes; "
    "the alarm clock retired before Tom got up."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Graders collect /output as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
