"""One line to your boss you'd never send.

Entry for make.fun's "One Line to Your Boss You'd Never Send" bounty.
The program writes exactly one line (at most 200 characters) to
/output/entry.txt, where the sealed scorer reads it.

The angle: the "temporary" cover that quietly became permanent.
Specific beats generic, so the line names the exact moment the
arrangement stopped being temporary -- a maternity leave three
years ago, a daughter starting preschool, and a job title that
never caught up with the job.
"""

import os
import sys

# The line itself. One sentence, one specific moment, no generic
# "my boss is annoying" filler: the three-year "temporary" cover,
# the preschool deadline that proves the time has passed, and the
# acting title with the original pay as the closing sting.
LINE = (
    "Three years ago I 'temporarily' covered Priya's maternity leave; "
    "her daughter starts preschool next month, and you still introduce "
    "me to clients as 'just helping out'; title: acting, pay: original."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> None:
    """Fail loudly rather than submit an invalid entry."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line:
        raise ValueError("entry must be one line, found a newline")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def write_entry(line: str, path: str = OUTPUT_PATH) -> str:
    """Write the line to the scorer's output path and return it."""
    check(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    # An optional argument overrides the output path for local runs;
    # the grader runs with no arguments and reads /output/entry.txt.
    path = argv[0] if argv else OUTPUT_PATH
    written = write_entry(LINE, path)
    print(f"wrote {len(LINE)} characters to {written}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
