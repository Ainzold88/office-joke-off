"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt by default, or $OUTPUT_DIR/entry.txt when that
environment variable is set. Deterministic, stdlib only: no network,
no randomness, no clock. The joke is written verbatim — the judge
scores the exact text, so nothing here is templated or normalised.
"""

import os

JOKE = "Our printer has printed my resignation letter twelve times \u2014 it knows I'm quitting before my boss does."

# Revision note: the joke is written verbatim, em-dash included — the
# judge scores the exact text, so no normalising or templating here.


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
