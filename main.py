"""One line to a boss that would never actually be sent."""

from pathlib import Path


ENTRY = (
    "You rescheduled our 1:1 six times, then wrote in my review that I don't "
    "'surface blockers early' — congratulations, you were the blocker, "
    "with a calendar invite."
)

MAX_CHARACTERS = 200


def validate(text: str) -> str:
    """Return the entry unchanged after checking the competition gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(text)} characters, over the limit")
    text.encode("utf-8")
    return text


def output_path() -> Path:
    """Use the harness output folder, with a local fallback for testing."""
    harness_output = Path("/output")
    try:
        harness_output.mkdir(parents=True, exist_ok=True)
        probe = harness_output / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
    except OSError:
        return Path(__file__).resolve().parent / "output" / "entry.txt"
    return harness_output / "entry.txt"


def main() -> None:
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
