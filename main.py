"""One-line excuse for being late (<=160 chars) to /output/entry.txt."""
import os

LINE = (
    "Sorry I'm late — I negotiated with my alarm for five more minutes "
    "and somehow woke up owing it an hour."
)


def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
