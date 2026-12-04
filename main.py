#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun bounty entry.

Writes one sales line to /output/entry.txt: a hand-polished mirror
pitched dead straight to a vampire, at $19, so he can check his cape
before the ball — even though the mirror can't see him back. The pair
is deliberately not the comb and the bald man: a mirror is the one
thing a vampire famously cannot use, which is exactly why the pitch
has to be convincing. Pure standard library, deterministic: every run
writes byte-identical output.
"""

import os

LINE = (
    "Hand-polished mirror, $19 — the vampire who owns one can finally "
    "check his cape before the ball, even if the mirror can't see him back."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters.
MAX_CHARS = 199


def main():
    line = LINE
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"entry line is {len(line)} characters, must be 1-{MAX_CHARS}")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if line != line.strip():
        raise SystemExit("entry line must not have leading or trailing whitespace")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in line):
        raise SystemExit("entry line must not hold control characters")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if "  " in line:
        raise SystemExit("entry must not hold double spaces")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != line + "\n":
        raise SystemExit("entry.txt does not match the entry line")
    if content.count("\n") != 1:
        raise SystemExit("entry.txt must hold exactly one line")


if __name__ == "__main__":
    main()
