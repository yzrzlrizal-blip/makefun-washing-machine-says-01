#!/usr/bin/env python3
"""What the Washing Machine Would Say - make.fun entry.

Writes the funniest one line a talking washing machine could say to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate: UTF-8 text, 1-280 characters, not only whitespace.
Pure standard library; no network, no secrets, no files outside this repo.
"""

import os
import sys

LINE = "I know where your missing sock goes. I just like watching you blame the dryer."

# The gate allows 1-280 characters; keep the limit as a named constant so a
# future line edit cannot silently break it.
MAX_CHARS = 280


def check_line(line: str) -> str | None:
    """Return an error message when the line breaks the gate, else None."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"entry is {len(line)} chars, must be 1-{MAX_CHARS}"
    if line.strip() == "":
        return "entry must not be only whitespace"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    return None


def main() -> int:
    error = check_line(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Re-read the file and verify the bytes on disk are exactly the line:
    # a trailing newline or a re-encoding would change the entry the judge
    # reads, so fail loudly instead of shipping a different text.
    with open(path, "rb") as f:
        data = f.read()
    if data.decode("utf-8") != LINE:
        print("verification failed: bytes on disk differ", file=sys.stderr)
        return 1
    if data.endswith(b"\n"):
        print("verification failed: entry must not end with a newline", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
