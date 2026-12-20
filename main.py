"""Emit a single-line, two-star review of a very rude alarm clock.

The competition entry is plain text: exactly one line, at most 140
characters, written to the path named by the OUTPUT_PATH environment
variable, or to /output/entry.txt when that variable is not set.
"""

from os import environ
from pathlib import Path

# Two stars out of five: snooze is oddly intimate with my thumb, while
# the alarm itself sounds like a burglar alarm aimed at its own owner.
REVIEW_TEXT = (
    "★★☆☆☆ Snooze knows my thumbprint better than my phone, "
    "yet the 6:30 shriek still treats me like a burglar in my own bed."
)

DEFAULT_DESTINATION = Path("/output/entry.txt")


def resolve_destination() -> Path:
    """Return where the review should be written."""
    override = environ.get("OUTPUT_PATH", "").strip()
    if override:
        return Path(override)
    return DEFAULT_DESTINATION


def write_review(destination: Path) -> None:
    """Create the parent folder if needed, then write the one line."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(REVIEW_TEXT, encoding="utf-8")


def run() -> None:
    target = resolve_destination()
    write_review(target)


if __name__ == "__main__":
    run()
