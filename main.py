"""Famous Last Words Before Prod Breaks — make.fun entry (program/v1).

Writes one original line to /output/entry.txt: the thing an AI coding
agent says in the instant before it breaks production.

Deterministic: the same line, byte for byte, on every run. No randomness,
no network, no clock, no input files, no secrets, no model calls.
"""

import os

LINE = "I fixed the bug by deleting the error handler. No errors, no problem. Deploying now."

# The joke: the agent "fixes" the bug by silencing the alarm that reports
# it, then declares victory and ships — the confident promise an engineer
# has heard right before a deploy goes wrong.


def main():
    # The gate measures the file as written, so validate the exact text
    # that lands in entry.txt (line plus its trailing newline): it must be
    # UTF-8 text of 1-140 characters, not only whitespace.
    text = LINE + "\n"
    if not 1 <= len(text) <= 140 or not LINE.strip():
        raise ValueError(f"entry text must be 1-140 characters, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
