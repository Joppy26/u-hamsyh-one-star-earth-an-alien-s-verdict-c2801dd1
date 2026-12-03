#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict - make.fun bounty
u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.

A deterministic program (Python 3, standard library only) that writes one
one-star review of Earth, as filed by a disappointed alien tourist, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

No randomness, no wall clock, no network: two runs write identical bytes.
"""
import os

REVIEW = ("The shuttle from the spaceport had no seats, only poles, "
          "and a driver who braked for sport. "
          "One star; the gift shop sells the same rock as the ground outside, for money.")


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(outdir, "entry.txt")
    os.makedirs(outdir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(f"wrote {path} ({len(REVIEW.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
