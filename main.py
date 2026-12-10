"""The One-Sentence Dev Horror Story.

Writes a single-sentence developer horror story (<=200 characters)
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

STORY = (
    "On Friday night I deployed to production, wiped the only database, "
    "and discovered the backups had failed silently for eleven months "
    "\u2014 the last good copy was a screenshot I took in 2019."
)


def main():
    # Gate self-check: one sentence, 1-200 characters, not only whitespace.
    text = STORY.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
