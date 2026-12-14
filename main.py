"""Write one honest excuse for missing a deadline to /output/entry.txt."""

CLAIM = "I said 'almost done' for three days"
REASON = "because 'I haven't started and the spreadsheet now scares me'"
PUNCHLINE = "felt too honest for standup."

LINE = f"{CLAIM} {REASON} {PUNCHLINE}"


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
