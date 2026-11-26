"""Haunted server room door sign.

Writes one funny sign for the door of a haunted server room to
/output/entry.txt, for make.fun's Funniest Sign on a Haunted Server
Room Door bounty. The sign is a single line of at most 120
characters, written like a real door sign: a deadpan warning that
the previous admin never really left.
"""

import os
from pathlib import Path

SIGN = "Do not knock. The previous admin still answers, and he has been dead for six years."

# The bounty gate only accepts 1 to 120 characters, so the sign is
# checked here before anything is written.
MAX_SIGN_CHARS = 120

OUTPUT_PATH = Path("/output/entry.txt")


def check_sign_length() -> None:
    """Refuse to write a sign the gate would reject for length."""
    if not 1 <= len(SIGN) <= MAX_SIGN_CHARS:
        raise ValueError(
            "sign must be 1 to 120 characters, got %d" % len(SIGN)
        )


def write_entry() -> None:
    """Write the sign to the output file, readable by every user."""
    check_sign_length()
    os.umask(0o022)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SIGN + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
