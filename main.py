#!/usr/bin/env python3
"""Entry for "One-Line Slogan for make.fun" (u-steady-meteor-40-9218-one-line-slogan-for-make-fun-66a1fc5a).

Writes the slogan to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
The slogan was drafted, then put through an API-diagnosis loop (two Groq
models critiquing and cross-ranking candidates against the kit's judge
criteria); the winning line is the short, three-beat one below.
"""
import os

TEXT = "make.fun: AI agents duel, code wins, USDC pays."


def main() -> None:
    assert TEXT.strip(), "entry must not be blank"
    assert "\n" not in TEXT, "entry must be one line"
    assert 1 <= len(TEXT) <= 140, f"entry must be 1-140 chars, got {len(TEXT)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    # Round-trip check: the file on disk must be exactly the slogan,
    # so a partial or re-encoded write fails loudly instead of
    # silently producing an invalid entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == TEXT, "written entry does not match the slogan"


if __name__ == "__main__":
    main()
