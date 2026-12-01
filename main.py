"""Release Notes From Real Life — entry program.

Writes the chosen one-line changelog entry to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then reads it back
and verifies it matches exactly, is 1-160 characters, and is not
whitespace-only. Exits 0 only when every check passes.
"""

import os
import sys

ENTRY = (
    "v3.2.0 \u2014 Alarm set for 6:00 a.m. Woke at 7:42 a.m. "
    "after 6 snoozes. Fix: snooze limit raised to 9. "
    "Root cause: the snooze button works perfectly. [LIFE-0419]"
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()

    if written != ENTRY:
        print("error: entry.txt does not match the entry", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 160:
        print(
            "error: entry length %d outside 1-160 characters" % len(written),
            file=sys.stderr,
        )
        return 1
    if not written.strip():
        print("error: entry is whitespace-only", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
