"""One-line cheeseburger recipe.

Writes a classic fast-food style cheeseburger recipe, in one
line of at most 160 characters, to /output/entry.txt. The
details that sell it: a toasted soft bun, crisp patty edges,
American cheese, and the warm wrap at the end.
"""
import os

ENTRY = (
    "Toast a soft bun; smash a thin salted patty till edges "
    "crisp, melt American cheese on it, add onion, pickles, "
    "ketchup, mustard, then wrap warm for one minute."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
