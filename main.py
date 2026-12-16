from pathlib import Path

REFUSAL_CLAUSE = "I can't refactor that function"
JUSTIFICATION_CLAUSE = (
    "it is load-bearing spaghetti, three services lean on its bugs, "
    "and the last person who touched it now sells insurance."
)
ENTRY_TEXT = ": ".join((REFUSAL_CLAUSE, JUSTIFICATION_CLAUSE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
