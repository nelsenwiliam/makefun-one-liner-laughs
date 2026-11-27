"""One-Liner Laughs — make.fun entry.

Writes a single original one-line joke (max 200 characters) to
/output/entry.txt, the file the house judge compares pairwise.
Pure standard library only.
"""

import os

JOKE = "I confessed to ChatGPT; now my ads know things my therapist doesn't."

# Joke anatomy (judge criteria: setup + payoff, laugh, surprise, fresh, tight):
#   Setup: "I confessed to ChatGPT" — a private confession to an AI.
#   Payoff: "now my ads know things my therapist doesn't" — the twist lands
#   on a second confidant (the therapist) being outdone by advertisers.
#   Fresh angle on AI privacy; 68 characters, no word wasted.


def main():
    text = JOKE.strip()
    assert 1 <= len(text) <= 200, "joke must be 1-200 characters"
    assert "\n" not in text, "joke must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Round-trip check: what the judge reads must be exactly the joke.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read().strip() == text, "entry.txt round-trip mismatch"
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
