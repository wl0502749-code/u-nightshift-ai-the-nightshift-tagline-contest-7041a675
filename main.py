#!/usr/bin/env python3
"""The Nightshift Tagline Contest entry.

Writes one tagline (under fifteen words) for Nightshift to
/output/entry.txt. The tagline names what Nightshift measures
(the real x402 agent-payments economy, on-chain), makes a concrete
claim, and carries the honesty angle: Nightshift publishes its
corrections instead of burying them.
"""

import os
import sys

TAGLINE = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain, and corrects itself in public."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = TAGLINE.strip()
    # Gate: UTF-8 text of 1 to 100 characters, not only whitespace.
    if not (1 <= len(text) <= 100) or not text.strip():
        print(f"tagline fails gate: {len(text)} chars", file=sys.stderr)
        return 1
    if len(text.split()) >= 15:
        print(f"tagline too long: {len(text.split())} words", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("tagline must be a single line", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
