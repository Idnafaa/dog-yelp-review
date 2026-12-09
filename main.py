"""A Dog's One-Line Yelp Review entry.

Candidates considered:
1. One-star vet: car ride promised, betrayal and thermometer delivered.
2. Five-star floor cheese: instant service, no reservation needed.
3. One-star vacuum: screams, eats toys, never pays rent.
4. Two-star mailman: smells of other dogs' secrets, suspicious routine.
5. Four-star bath: dignity lost, peanut butter saved the venue.

Candidate 2 won: pure dog priorities (speed of dropped food beats
everything), a real Yelp voice, and a last clause that lands.
"""

import os
from pathlib import Path

STARS = "★★★★★"
VENUE = "Floor cheese"
VERDICT = (
    "no reservation, served in under a second, perfectly aged—"
    "finally, a restaurant that understands urgency."
)
REVIEW = f"{STARS} {VENUE}: {VERDICT}"


def destination() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, one line.
    if "\n" in REVIEW or not 1 <= len(REVIEW) <= 200:
        raise ValueError(f"review is {len(REVIEW)} characters, gate is 200")
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
