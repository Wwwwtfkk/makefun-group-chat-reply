"""The One Reply That Ends Any Group-Chat Argument: /output/entry.txt."""
import os

# Mock-official ruling: everyone wins, dinner settles it.
LINE = (
    "Motion carried: we're all right, nobody's convinced, and dinner's "
    "at seven — bring dessert, not evidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
