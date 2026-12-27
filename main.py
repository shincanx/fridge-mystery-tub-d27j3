"""The Fridge Will Not Testify.

A one-line complaint from the appliance that has seen everything
and labelled none of it, because labelling was never its job.

The scene is familiar to anyone who has opened their own fridge
with the confidence of a detective and the evidence of a gambler:
an unmarked tub, no date, no name, no mercy, and a hopeful sniff
performed as if the cold box might finally break its silence.

That sniff is the whole joke. The owner outsources memory to
the fridge, then treats the fridge like a witness who was
present at the crime and is now refusing to cooperate.

But the fridge kept the tub cold. It did not cook it, name it,
date it, or promise to remember which Sunday it came from.

So the complaint lands where it should: not on the mystery,
but on the human expecting testimony from an appliance whose
only sworn statement is a low, steady hum.
"""

import os
from pathlib import Path

# The exact entry line: one sentence, one accusation, no labels.
ENTRY_TEXT = (
    "You label nothing, date nothing, and then sniff a mystery tub "
    "like I'm supposed to testify."
)


def main() -> None:
    # Guard the brief before writing: one line, within 1-280 characters.
    # The fridge may refuse to testify, but the entry still has to
    # arrive as a single, complete, unlabelled sentence of its own.
    assert "\n" not in ENTRY_TEXT
    assert 1 <= len(ENTRY_TEXT) <= 280
    # The grader names the output directory; /output is the default.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # Create the directory so a clean grader run never fails on setup.
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write the single line exactly, with one trailing newline.
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
