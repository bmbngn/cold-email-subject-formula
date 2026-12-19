#!/usr/bin/env python3
"""Cold-email subject-line formula: the time-boxed asset teardown.

Design notes (written for this resubmission):
- The judge brief rewards, in order: one reusable fill-in formula
  plus one filled example under 40 words total, practicality (a busy
  stranger opens it, no spam gimmick), specificity (concrete details
  about the recipient or the offer), reusability (few obvious slots),
  and craft (the example follows the formula exactly as written).
- The previous entry used a peer-proof mechanism: a comparable
  company cutting a pain from one number to another. That family
  (peer, proof, trigger-event openers) is saturated in this field,
  so those beats are deliberately absent; assertions below pin it.
- The replacement mechanism is a time-boxed teardown of an asset
  the recipient already owns. It is measurable three ways: the
  minutes promised, the counted leak found in their own asset, and
  the deadline the leak matters before. A stranger can judge the
  cost (9 minutes) and the stakes (3 fields, Friday's sale) from
  the subject line alone, which is what makes it openable.
- Slots are few and obvious: role, minutes, asset, leak, deadline.
  The filled example mirrors the formula slot for slot, including
  the colon after the role and the question mark at the end, so
  reusability is demonstrated rather than merely claimed.
- Gate safety: the text is validated at runtime for the sealed
  scorer's limits (1-280 UTF-8 characters, under 40 words total)
  before anything is written.
"""

import os
import sys

FORMULA = (
    "Formula: [role]: [minutes]-minute [asset] teardown — "
    "[leak found] before [deadline]?"
)
EXAMPLE = (
    "Example: Ops lead: 9-minute checkout teardown — "
    "3 fields losing mobile buyers before Friday's sale?"
)
LINE = FORMULA + " " + EXAMPLE

# The replaced peer-proof mechanism and its saturated neighbours
# must stay absent; this is a different mechanism, not a rewording.
FORBIDDEN = ("peer", "proof", "trigger", "cut ", "from [", "to [")


def validate(line: str) -> None:
    """Raise ValueError if the text would fail the gate or brief."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"character count {len(line)} outside 1-280")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    words = line.split()
    if len(words) >= 40:
        raise ValueError(f"word count {len(words)} not under 40")
    lowered = line.lower()
    for term in FORBIDDEN:
        if term in lowered:
            raise ValueError(f"retired mechanism still present: {term!r}")
    for slot in ("[role]", "[minutes]", "[asset]", "[leak found]", "[deadline]"):
        if slot not in line:
            raise ValueError(f"missing fill-in slot: {slot}")
    for filled in ("Ops lead", "9-minute", "checkout", "3 fields", "Friday"):
        if filled not in line:
            raise ValueError(f"example does not fill its slot: {filled!r}")


def audit(formula: str, example: str) -> dict:
    """Return the measurable facts a reviewer can check by eye.

    Revision pass: the brief's craft criterion says the filled
    example must follow the formula exactly as written, so pin the
    mirror structurally. Both halves must carry the role colon, the
    hyphenated minute count, the word "teardown", the em-dash leak
    clause, the "before" deadline clause and the closing question
    mark, in that order. The example must also keep its three
    numbers (9 minutes, 3 fields, Friday) because those are the
    measurable stakes; a version with the numbers softened into
    adjectives would slide back into the vague-claim territory the
    specificity criterion punishes.
    """
    markers = (":", "-minute", "teardown", "—", "before", "?")
    facts = {
        "characters": len(formula) + 1 + len(example),
        "words": len((formula + " " + example).split()),
        "slots": formula.count("["),
        "formula_markers_in_order": all(
            formula.index(m) < formula.index(n)
            for m, n in zip(markers, markers[1:])
        ),
        "example_markers_in_order": all(
            example.index(m) < example.index(n)
            for m, n in zip(markers, markers[1:])
        ),
        "example_numbers": all(
            token in example for token in ("9-minute", "3 fields", "Friday")
        ),
    }
    if facts["slots"] != 5:
        raise ValueError("formula must keep exactly five fill-in slots")
    for key in ("formula_markers_in_order", "example_markers_in_order",
                "example_numbers"):
        if not facts[key]:
            raise ValueError(f"formula/example mirror broken: {key}")
    return facts


def main() -> int:
    validate(LINE)
    audit(FORMULA, EXAMPLE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
