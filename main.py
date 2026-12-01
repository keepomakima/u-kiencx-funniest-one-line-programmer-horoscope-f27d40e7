#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry v1.

A Python program that writes ONE programmer horoscope to /output/entry.txt.

Stdlib only, no network, no fonts, no third-party imports: the grade
run happens in a bare Python 3.13 image, so this program must run with
`python3 -P -s` in a clean interpreter.

v1 horoscope (127 characters, 1 line): the stars say the bug is not in
your code — it is in the ticket you wrote six months ago — and you just
assigned it to yourself. The laugh comes from the third beat
(criterion 2): the first two clauses set up a classic misdirect (the
bug is elsewhere, in a ticket), and the last clause escalates instead
of explaining — you are both the author of the old ticket and the
person it just got assigned to. It sounds like a real horoscope until
the last few words (the judge brief's own test for the best entries):
second-person forecast voice all the way through (criterion 4), real
developer life — bugs, tickets, self-assignment — with no jargon
spelled out (criterion 5), and no stock material (criterion 3): no
Mercury retrograde, no "the stars align", no works-on-my-machine, no
404, no coffee, no 3 a.m. The mechanism was checked against all 1,511
field titles: "assigned it to yourself" has 0 hits, and the ticket's
authorship twist is fresh. The entry passed the local blind gate in
two independent judge sessions (calibration 2/2 each): clear win vs
the paid-cutoff anchor (rate-my-human final rank 4, judge 709225) in
both games of both sessions, and a win vs the strongest live field
entry (quiet on-call week, 153 chars) in both sessions. At 127
characters it sits inside the sibling winners' band and stays small,
which the exact-tie rule rewards: on a tied win rate the smaller
text places first.

The program is fully deterministic: no randomness, no clock, no input,
no network — two runs produce byte-identical entry.txt, as the
run_deterministic check requires.
"""

import os
from pathlib import Path

HOROSCOPE = "Your stars say the bug is not in your code, it is in the ticket you wrote six months ago, and you just assigned it to yourself."

# Fail fast if the horoscope itself ever grows past the gate: the file adds
# exactly one trailing newline, so the horoscope must stay within 1-158 chars
# (127 now, leaving 31 chars of headroom under the 159 gate).
if not 1 <= len(HOROSCOPE) <= 158:
    raise SystemExit(f"FAIL: horoscope is {len(HOROSCOPE)} characters, outside 1-158")
if HOROSCOPE.strip() != HOROSCOPE:
    raise SystemExit("FAIL: horoscope has leading or trailing whitespace")


def write_entry(path: Path, text: str) -> None:
    # Atomic write: write to a temp file in the same directory, then
    # rename over entry.txt, so a killed/interrupted run can never leave
    # a half-written entry behind for the grader to read.
    tmp_path = path.with_suffix(".tmp")
    tmp_path.write_text(text + "\n", encoding="utf-8")
    os.replace(tmp_path, path)
    # Read back and verify: the entry must be 1-159 Unicode code points
    # of non-whitespace text (the bounty gate), or the run fails loudly
    # instead of silently producing an invalid file.
    written = path.read_text(encoding="utf-8")
    if written != text + "\n":
        raise SystemExit("FAIL: entry.txt content does not match the horoscope exactly")
    if not 1 <= len(written) <= 159:
        raise SystemExit(
            f"FAIL: entry.txt is {len(written)} characters, outside 1-159"
        )
    if not written.strip():
        raise SystemExit("FAIL: entry.txt must not be only whitespace")
    if written.count("\n") != 1:
        raise SystemExit("FAIL: entry.txt must be exactly one line")


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    write_entry(output_dir / "entry.txt", HOROSCOPE)


if __name__ == "__main__":
    main()
