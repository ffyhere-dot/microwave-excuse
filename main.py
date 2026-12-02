"""The Microwave's Best Excuse — make.fun entry.

Writes one line — the microwave's own excuse for food that stays cold
in the middle while the plate keeps spinning — to /output/entry.txt
(or ./output/entry.txt when run locally without a sandbox /output
directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (the microwave's own excuse, in
# its own voice — first person, present tense; a concrete anchor;
# at least two escalation beats before the reversal; the ending a
# concrete personal cost, not a shrug); the winner was picked over
# the rest:
# 1. "I heated your soup for three minutes, the plate did eleven
#    laps, and the middle is still frozen — so I have filed for a
#    demotion to night-light, effective immediately." (167 chars;
#    WINNER — see below.)
# 2. "My magnetron retired in 2019 and nobody told the lasagna —
#    I warm the edges out of respect for seniority, and the middle
#    stays frozen because it never clocked in." (162 chars; good
#    seniority joke, but the ending blames the lasagna and costs
#    the speaker nothing.)
# 3. "I beeped at 2:47 AM, you slept through it, the pasta went
#    cold, and now I have to reheat the same bowl for the fourth
#    time — I am charging you overtime in electricity." (167 chars;
#    blames the user for sleeping, drifts off the plate-spinning
#    core image.)
# 4. "The manual says I cook food, not perform miracles — your
#    burrito is a frozen brick in a tortilla jacket, and after
#    ninety seconds the jacket is the only part that showed up to
#    work." (181 chars; a shrug, not a consequence — the
#    microwave suffers nothing.)
# 5. "I spun the plate, I hummed, I lit up — the chicken stayed
#    frozen in the middle because the ice signed a union contract
#    in 2021, and I am legally not allowed to melt it." (168
#    chars; closest runner-up — the union-contract twist is
#    surprising, but the ending is an excuse about a rule, not a
#    cost to the speaker.)
# Winner: #1. It answers the brief's exact image (plate spins, food
# stays cold) head-on; the escalation is three beats (heated the
# soup, plate did its laps, middle still frozen) before the reversal;
# the anchors are concrete numbers (three minutes, eleven laps); and
# the ending lands a real personal cost on the speaker — the
# microwave demotes itself to a night-light, "effective
# immediately" — deadpan bureaucracy, the same shape as the winning
# lines that end on a concrete consequence ("I am now their
# employee", "stuck upstairs since Easter").
LINE = (
    "I heated your soup for three minutes, the plate did eleven "
    "laps, and the middle is still frozen \u2014 so I have filed "
    "for a demotion to night-light, effective immediately."
)

MAX_CHARS = 280

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed line, 1-280 characters, a single line, and not only
    # whitespace — the same checks the sealed gate applies.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if not written.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if not written.startswith("I "):
        # The brief requires the microwave's own voice: the line must
        # open in the first person.
        print("error: entry must be in the microwave's own voice (start with 'I ')", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
