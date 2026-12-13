"""One Line to Your Boss You'd Never Send — make.fun entry (resubmit).

Writes the 95-character line to /output/entry.txt (or $OUTPUT_PATH),
then reads it back and self-checks: exactly one line, 1-200 chars.

WHY RESUBMIT: the previous entry (repo one-line-to-your-boss) scored
44.33% live, rank #3,106/4,263 in blind round 1 — below the median, and
far outside the top-500 cut for the final heat. Its own in-repo
mock-judge had scored it 25/25, which the live result proves was
inflated: the punchline "keep the difference" is an arithmetic joke
that needs a beat to parse, and criterion 2 of the judge brief says
the line must land in ONE read, "rather than needing the joke
explained". The new line keeps the old one's winning structure (the
boss's own logic turned back on him as a deadpan consequence) but
removes the arithmetic step: the turn is one beat, not a calculation.

MOCK-JUDGE (scored 0-5 on the judge's five criteria, in order):
  1. A line you would say to your boss if there were no consequences
  2. Humour lands in one read, no explanation needed
  3. Specific: names an exact boss moment, not a generic work joke
  4. Relatable: every reader has typed and deleted this exact message
  5. Honest to the no-consequences premise, not corporate-safe

OLD line, re-scored honestly against its LIVE 44.33% (was 25/25 in-repo):
  "You gave me 'exceeds expectations' and a 0% raise, so this year
  I'll aim for 'meets expectations' and keep the difference."
  Scores: 5, 2, 5, 4, 4 = 20/25. Criterion 2 is the wound: "keep the
  difference" only lands after the reader subtracts "meets" from
  "exceeds". Criterion 5 loses a point too: "aim for 'meets
  expectations'" is a calculated threat, not a blurted truth.

Candidates for the resubmit (all one line, fresh detail NOT in the
kit's example list — 2am ping, final_v7_REAL, nephew promotion,
all-hands stolen idea, 6pm Friday quick question, meeting-as-email —
because half the field will write some version of those):
  A (pizza party, 97 chars) — "You said 'we're a family here' — so
     this Christmas, family would like a raise, not a pizza party."
     Scores: 5, 4, 4, 5, 4 = 22/25. Lands in one read and is very
     relatable, but the pizza-party-instead-of-a-raise moment is a
     well-worn meme; specificity is only 4.
  B ("noted", 103 chars) — "You replied 'noted' to my three-page
     report — so from now on, my updates will also be one word:
     'done'."  Scores: 5, 4, 5, 4, 4 = 22/25. An exact moment and a
     clean turn, but the second clause is a policy announcement, not
     a line you would actually blurt to your boss.
  C (pay gap + trained him, 95 chars) — WINNER. "You pay the new
     hire more than me for the job I trained him for — so he can
     train the next one."
     Scores: 5, 4, 5, 4, 5 = 23/25. Direct address ("You pay...").
     One specific, painful, fresh moment: you trained the new hire
     who earns more than you. The turn is a single deadpan
     consequence in the boss's own logic — if he does the job, he
     can train the next one — no arithmetic, no insult, no mocking
     punchline. It is exactly the line an employee blurts with no
     consequences left to fear.

Head-to-head vs the old line on the judge brief, criterion by
criterion in order: (1) both are direct address — tie. (2) Humour:
C wins clearly — its turn lands in one read, the old line's needs
a calculation. (3) Specificity: tie — both name one exact moment.
(4) Relatability: tie — both are moments every employee knows.
(5) Honesty: C wins — a blurted consequence, not a calculated
threat. C beats the old line 23-20, and the gap is exactly on the
criterion the brief weights most after direct address (humour in
one read). The old line's live 44.33% came from losing exactly
those pairwise games; C is built to win them.
"""

import os
import sys

# One concrete detail, deadpan: you trained the new hire who earns
# more than you for that very job — so he can train the next one.
ENTRY = (
    "You pay the new hire more than me for the job I trained him for "
    "\u2014 so he can train the next one."
)

# The previous submission's line (repo one-line-to-your-boss, submission
# 01a26ce5-a44a-70a2-87e7-0d6e3abb892e, 44.33% round 1). A resubmit that
# repeats it would be a duplicate and never be judged, so the build
# refuses to write it.
OLD_ENTRY = (
    "You gave me 'exceeds expectations' and a 0% raise, so this year "
    "I'll aim for 'meets expectations' and keep the difference."
)

TERMINAL_PUNCTUATION = (".", "!", "?")


def main() -> None:
    quiet = "--quiet" in sys.argv[1:]
    os.umask(0o022)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    with open(output_path, "r", encoding="utf-8") as f:
        content = f.read()
    assert ENTRY != OLD_ENTRY, "entry must not duplicate the previous submission"
    assert content == ENTRY + "\n", "output differs from ENTRY"
    assert ENTRY.startswith("You pay the new hire"), "entry must start with 'You pay the new hire'"
    assert ENTRY.endswith("next one."), "entry must end with 'next one.'"
    text = content.rstrip("\n")
    assert text.count("\n") == 0, "entry must be exactly one line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "  " not in text, "entry must not contain double spaces"
    assert text.endswith(TERMINAL_PUNCTUATION), "entry must end with terminal punctuation"
    if not quiet:
        print(f"Wrote {len(text)}-character entry to {output_path}")


if __name__ == "__main__":
    main()
