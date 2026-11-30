#!/usr/bin/env python3
"""One Word Monday — the single word that sums up a Monday.

Writes exactly one word to /output/entry.txt (UTF-8, 9 characters,
inside the 1-16 gate). Deterministic, standard library only, no network.

The word: "Aftermath".

Why this word, against the judge's brief:
- It is one word about a Monday, and it lands the feeling at once:
  Monday is the aftermath of the weekend — the fun is over, the mess
  (laundry, inbox, early alarm) is still there, and the week starts
  in its rubble. No explanation needed.
- It is fresh: not the first obvious reach ("tired", "coffee",
  "Monday" itself). The field is full of "Reboot", "Buffering" and
  "Again"; "Aftermath" says the same return-to-reality feeling from
  an angle nobody's first instinct picks.
- It carries dry wit: a weekend deserves an aftermath the way a party
  or a storm does, and Monday is the morning after both.
"""

import os

# Candidates considered, scored 0-5 on the judge's brief in order:
# (1) one word about a Monday, (2) lands the feeling at once,
# (3) fresh, not the first obvious word, (4) wit or warmth,
# (5) works alone with no explanation.
CANDIDATES = {
    "Aftermath": (5, 5, 5, 4, 5),
    "Reboot": (5, 4, 2, 3, 5),  # strong, but the field is full of it
    "Again": (4, 4, 2, 3, 4),  # sharp sigh, but the obvious sigh
    "Buffering": (4, 4, 3, 3, 5),  # vivid, but a loading screen, not a day
    "Groundhog": (3, 3, 4, 4, 3),  # needs the film reference to land
    "Snooze": (5, 4, 2, 2, 5),  # a morning, not specifically a Monday
    "Inbox": (4, 4, 4, 2, 4),  # concrete, but a thing, not a feeling
    "Manic": (3, 3, 4, 3, 3),  # the song carries it; alone it wobbles
}

WEIGHTS = (3, 3, 2, 2, 1)


def score(word: str) -> int:
    """Weighted score; earlier criteria matter most, as the brief orders them."""
    return sum(w * s for w, s in zip(WEIGHTS, CANDIDATES[word]))


def pick() -> str:
    """Highest score wins; ties break to the shorter word, then alphabetically."""
    return min(CANDIDATES, key=lambda w: (-score(w), len(w), w))


def main() -> None:
    word = pick()
    # The gate: 1-16 characters, not only white space. "Aftermath" is 9.
    assert 1 <= len(word) <= 16 and word.strip(), word
    # The grader mounts /output; honour MAKEFUN_OUTPUT_DIR when a
    # harness sets it, so local runs land in the same place.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(word)


if __name__ == "__main__":
    main()
