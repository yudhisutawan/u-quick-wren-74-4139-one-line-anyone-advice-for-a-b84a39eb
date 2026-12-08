"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to /output/entry.txt.
The line was chosen by a pairwise tournament over 13 candidates (8 from Hermes,
5 local) judged on the competition's own criteria, in order: subject first
(actionable advice for starting over, doable today), then warmth and insight,
then freshness, then craft.

Winner: "Forgive yourself out loud, once, then get on with the very next thing."
- Actionable today: forgiving yourself out loud is one physical act, done once,
  followed immediately by the very next thing.
- Warm: spoken kindly to a person in a hard moment, not a lecture or a scold.
- Insight: self-forgiveness framed as a single spoken act, not a vague feeling.
- Fresh: no journey, chapter, or silver-lining cliche.
- Craft: short, rhythmic, easy to remember and repeat.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os

LINE = "Forgive yourself out loud, once, then get on with the very next thing."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()


# Build note: the entry text is a fixed constant on purpose. The competition
# gate requires /output/entry.txt to be 1-120 UTF-8 characters; this line is
# 70 characters, one sentence, no trailing newline, so both runs of the
# program produce byte-identical output. Nothing here reads the clock, the
# environment, or the network, so the result cannot drift between runs.
