#!/usr/bin/env python3
"""One Funny Line — make.fun entry.

Writes one funny line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
outside the grader).

FINAL line (92 characters, plain ASCII, one line):
"My screen time report filed for custody of my attention, and honestly, it has a strong case."

Why this line, against the judge's brief (most important first):
1. Genuinely funny, setup + payoff (twice): the setup is the screen time
   report; the first payoff is the legal metaphor, it "filed for custody
   of my attention"; the second payoff is the self-deprecating admission,
   "and honestly, it has a strong case". The joke lands, then lands again.
2. Surprise: a custody battle is an angle nobody expects from a screen
   time report, and the second beat ("it has a strong case") turns the
   joke back on the speaker instead of repeating the first twist.
3. Fresh: no stock format (no bar, no therapist, no "my wife", no airplane
   food). The custody metaphor applied to attention is not a joke the
   judge has heard twice.
4. Economical: 92 characters, every word earns its place; cutting any
   clause kills one of the two payoffs.
5. Sounds right out loud: "filed for custody of my attention" has a clean
   beat, then "and honestly, it has a strong case" lands as the punchline.

Candidates considered and rejected (head-to-head, v1 evaluation):
- "My smartwatch congratulated me on my workout, which was just me
  running late." Strong and relatable, but "workout = running late" is a
  joke format the judge has heard before; loses on freshness (criterion 3).
- "I finally organized my inbox: now I have zero unread emails and one
  unread life." Elegant payoff ("one unread life"), but more poetic than
  funny; loses on criterion 1.
- "My to-do list and I broke up: it kept adding things, and I kept
  ghosting it." Good personification, but "ghosting" is familiar wording;
  loses on freshness to the custody metaphor.
- "I told my plants I was going on vacation and now they're thriving out
  of spite." Charming, but a single beat; the final line's second beat
  wins on criterion 1.
- "I told my AI to write me a joke, and it billed me for emotional
  labor." Short and meta, but "emotional labor" is tired phrasing and the
  turn is thinner than a custody filing.
- "I asked my smart speaker to play something relaxing, and it started
  reading my unread emails aloud." Good twist, but 101 characters for one
  beat; loses on economy (criterion 4).

Deterministic, stdlib only, no network, no input.

v2 stress test (line unchanged, reasoning recorded):
- Shorter one-beat variant, "My screen time report filed for custody of
  my attention." (65 chars): cleaner and smaller (helps the size
  tie-break), but it drops the second payoff, "it has a strong case",
  which is the self-own that makes the line funnier rather than just
  clever. Criterion 1 outranks the tie-break, which only matters on an
  exact rate tie. Kept the two-beat version.
- "is suing me for custody" vs "filed for custody": "filed" is the real
  legal idiom and sounds righter aloud; "suing" is louder but less exact.
  Kept "filed".
- "frankly" vs "honestly" before "it has a strong case": "honestly" is
  more conversational aloud. Kept "honestly".
"""

import os

ENTRY = (
    "My screen time report filed for custody of my attention, "
    "and honestly, it has a strong case."
)


def output_path() -> str:
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR/entry.txt when set,
    otherwise the competition default /output/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-200 UTF-8 characters,
    # not only whitespace. Fail loudly instead of writing an invalid entry.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry fails the gate"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    ENTRY.encode("ascii")  # plain ASCII only, no em dash or smart quotes
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write the line exactly, no trailing newline: the file is the entry,
    # byte for byte, and fewer bytes helps the size tie-break.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
