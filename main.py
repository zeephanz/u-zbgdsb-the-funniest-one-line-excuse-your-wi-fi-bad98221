import os

LINE = (
    "Sorry, I dropped your call when the Roomba parked on my power cord "
    "and demanded loyalty \u2014 it cleans under the couch; you just "
    "complain about buffering."
)


def main() -> None:
    # Gate self-check: exactly one line, 1-160 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160, len(LINE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
