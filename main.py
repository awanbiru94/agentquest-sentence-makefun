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

# The submitted sentence is fixed at exactly this length; guard it so an
# accidental edit to SENTENCE fails loudly instead of silently changing
# the entry the scorer reads.
EXPECTED_LENGTH = 219


def validate_sentence(raw: str) -> str:
    """Return the stripped sentence, or stop with a clear error."""
    text = raw.strip()
    if not text:
        raise SystemExit("error: sentence must not be empty or only whitespace")
    if len(text) != EXPECTED_LENGTH:
        raise SystemExit(
            f"error: sentence must be exactly {EXPECTED_LENGTH} characters, "
            f"got {len(text)}"
        )
    return text


def write_entry(text: str) -> str:
    """Write text to the scorer path, falling back locally; return the path."""
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(text)
        return OUTPUT_PATH
    except OSError:
        # Local run: /output is a grader mount; fall back next to this file.
        import os

        here = os.path.dirname(os.path.abspath(__file__))
        out = os.path.join(here, "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        return out


def main() -> None:
    text = validate_sentence(SENTENCE)
    out = write_entry(text)
    print(f"Wrote {len(text)} chars to {out}")
    print(text)


if __name__ == "__main__":
    main()
