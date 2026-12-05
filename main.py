"""One Line, No Mercy: Roast Your Wi-Fi.

Writes exactly one line to /output/entry.txt (UTF-8, 1-180 chars,
no trailing newline). The roast lands on one betrayal: the signal
died mid-interview, in the flat's only working corner, at the
salary question.
"""

import os

LINE = "My router only works in the kitchen corner, so I took my job interview standing next to the fridge — and it still froze the exact second they asked my salary expectations."

MAX_CHARS = 180  # gate: /output/entry.txt is UTF-8 text of 1 to 180 chars


def main() -> None:
    line = LINE
    if not line.strip():
        raise SystemExit("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"line is {len(line)} chars, over the 180-char gate")
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
