#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest (make.fun).

Writes a single growth idea -- one sentence, 219 characters -- to
/output/entry.txt, where the sealed scorer reads it.

The idea: a shared squad badge. Three friends share one badge that levels
up only on days all three check in, and any teammate may spend one spare
check-in a week to rescue the squad's streak. Solo streak ideas flood this
bounty; a shared badge turns retention into a social obligation -- the
badge itself pulls friends back every day -- so it drives both daily
check-ins and badge mints/level-ups at once. It is concrete (a 3-person
squad, one shared badge, one rescue a week), plausible (social
accountability is the strongest retention mechanic in consumer apps, and
the weekly rescue keeps one missed day from killing the habit), and clear
on one reading.
"""

SENTENCE = (
    "Let three friends share one squad badge that levels up only on days "
    "all three check in, and let a teammate spend one spare check-in a "
    "week to rescue the streak \u2014 so the badge itself keeps pulling "
    "friends back every day."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, gate needs 1-240"
    assert text.strip(), "sentence must not be only whitespace"
    try:
        out = OUTPUT_PATH
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run: /output is a grader mount; fall back next to this file.
        import os

        here = os.path.dirname(os.path.abspath(__file__))
        out = os.path.join(here, "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"Wrote {len(text)} chars to {out}")
    print(text)


if __name__ == "__main__":
    main()
