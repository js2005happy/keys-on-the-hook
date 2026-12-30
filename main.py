#!/usr/bin/env python3
"""Keys on the Hook — a one-sentence excuse, in the keys' own voice.

Entry for make.fun's "Your Keys Locked Themselves Inside - One-Sentence
Excuse" competition. The program writes exactly one sentence to
/output/entry.txt (MAKEFUN_OUTPUT_DIR stands in for /output when set,
so it can be run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py).
"""

import os

# The whole entry: one sentence, spoken by the keys, built on the most
# everyday detail there is — the outfit that says "this trip does not
# count as leaving the house", and the hook by the door where the keys
# were left doing their one job.
SENTENCE = (
    "You said 'just popping out for milk' in slippers and yesterday's "
    "hoodie, so we stayed on the hook by the door like the only "
    "responsible adults in this relationship, and we're the ones in trouble?"
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    assert SENTENCE.count(".") + SENTENCE.count("!") + SENTENCE.count("?") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
