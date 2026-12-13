"""Write the one line I would never send my boss to /output/entry.txt.

The moment: a manager shares their screen in a meeting and, beside the
speaker's name in a notes doc, everyone can read "flight risk — keep an
eye on him". The reply that stays in the drafts folder is below.
"""

import os

LINE = (
    "When you shared your screen, 'flight risk — keep an eye on him' "
    "sat beside my name; update: two interviews this week, and you're "
    "the reference I won't use."
)

MAX_CHARACTERS = 200


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    if not line.strip():
        raise ValueError("the line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be exactly one line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"the line is {len(line)} characters; the limit is {MAX_CHARACTERS}"
        )
    return line


def main() -> None:
    line = validate(LINE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters to {output_path}")


if __name__ == "__main__":
    main()
