"""Name a Tiny Holiday for Today — entry printer."""

NAME = "Mabel's 11-Minute Porch Parliament"
CELEBRATION = (
    "Take tea outside, let the cold vote first, then wave at one "
    "passing dog like a returning mayor."
)
ENTRY = f"{NAME}: {CELEBRATION}"
LIMIT = 140


def validate(entry: str) -> str:
    if len(entry) > LIMIT:
        raise ValueError(f"entry too long: {len(entry)} > {LIMIT} chars")
    if ": " not in entry:
        raise ValueError("entry must be '<holiday name>: <celebration>'")
    return entry


def main() -> None:
    print(validate(ENTRY))


if __name__ == "__main__":
    main()
