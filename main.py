#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late (make.fun) — program/v1.

Writes one excuse for being late to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

EXCUSE = (
    "Sorry I'm late — I put both contact lenses in one eye "
    "and spent ten minutes blinking in high definition."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    # The grader reads the output as another user: file world-readable.
    # Never chmod the output directory itself.
    os.chmod(output_path, 0o644)
    # Self-check against the gate: 1-140 characters of UTF-8, one line.
    # Read the file back and fail loudly rather than ship a truncated line.
    with open(output_path, "rb") as f:
        written = f.read()
    assert written == EXCUSE.encode("utf-8"), "entry.txt bytes differ"
    assert 1 <= len(EXCUSE) <= 140, "excuse outside the 1-140 character gate"
    assert "\n" not in EXCUSE and EXCUSE.strip(), "excuse is not one line"


if __name__ == "__main__":
    main()
