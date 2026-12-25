"""How to Look Busy — the router's excuse, one line to /output/entry.txt."""
from pathlib import Path

TEXT = (
    "I dropped your call the second you asked 'can everyone see my screen?' "
    "while sharing a tab called 'how to look busy on calls'."
)


def emit() -> None:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"line is {len(TEXT)} chars; the gate allows 1-160")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
