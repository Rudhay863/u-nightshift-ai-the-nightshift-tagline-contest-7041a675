#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes one tagline (under 15 words) for Nightshift, the AI agent that
measures the real x402 agent-payments economy on-chain and publishes
honest numbers, corrections included.
"""

import os

TAGLINE = (
    "Nightshift measures the x402 agent-payments economy on-chain, "
    "and corrects its numbers in public."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = TAGLINE.strip()
    assert 1 <= len(text) <= 100, f"tagline must be 1-100 chars, got {len(text)}"
    assert len(text.split()) < 15, f"tagline must be under 15 words, got {len(text.split())}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
