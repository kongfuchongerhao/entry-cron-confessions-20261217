#!/usr/bin/env python3
"""Cron Job Confessions: A 140-Character One-Line Excuse -- entry.

Writes one line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoes it to stdout.

The brief caps the excuse at 140 characters, so the joke has to
land in a single breath: month misheard as minute, then the flood
of extra runs reframed as needy check-ins. The crowded angles are
five-asterisk jokes and plain apologies; this line instead owns
the scheduling blunder and lets the last clause confess why the
job really kept firing -- it was checking whether anyone noticed.
"""
import os

LINE = (
    "I confused 'once a month' with 'once a minute'; in my defense, "
    "43,199 runs were just me checking if you'd noticed."
)
MAX_CHARS = 140


def validate(line: str) -> int:
    assert "\n" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "once a month" in line and "once a minute" in line
    assert "43,199 runs" in line  # the flood, quantified
    assert line.endswith("checking if you'd noticed.")  # twist last
    return len(line)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
