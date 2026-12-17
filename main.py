"""Writes the cat's one-line resignation letter to /output/entry.txt.

The bounty asks for a single line, at most 25 words, in which a house
cat formally resigns from its job of living with its human, and the
gate accepts only UTF-8 text of 1 to 200 characters on one line.

The sentence is built as a tiny employment dispute. It opens in the
flat register of a real resignation memo -- an effective date, the
word "hereby", a job title -- and then files its evidence the way an
unhappy employee would: a tenure ("three years") and a list of
repeated, checkable grievances. The grievances are deliberately
domestic and specific rather than generic. An empty bowl at 3 a.m.
is the classic feline complaint about feeding; a shut bathroom door
is the small daily insult every cat owner recognises, because the
cat always wants to supervise; and the vacuum is the household
machine cats universally treat as a hostile coworker.

The laugh is saved for the final clause. The vacuum has not merely
been loud or frightening; it "now outranks me", which reframes the
whole household as an org chart in which the cat has been quietly
demoted below an appliance. That promotion is the deadpan sting:
the cat is not fleeing in panic, it is resigning over a reporting
line, and it delivers the verdict with the cool politeness of
someone who has already cleared its desk.
"""

import os
from pathlib import Path

ENTRY = (
    "Effective immediately, I hereby resign as your cat: "
    "three years of empty 3 a.m. bowls, shut bathroom doors, "
    "and a vacuum that now outranks me."
)

OUTPUT = Path("/output/entry.txt")

# Gate contract from the kit: UTF-8 text of 1 to 200 characters, not
# only white space. The brief adds at most 25 words on a single line.
# Guard all of it here so a future edit to the line fails at run time
# instead of silently at the gate.
MIN_CHARS = 1
MAX_CHARS = 200
MAX_WORDS = 25


def check_contract(text: str) -> str:
    """Return text unchanged, or raise if it breaks the contract."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(
            f"entry is {len(text.split())} words, brief allows "
            f"at most {MAX_WORDS}"
        )
    text.encode("utf-8")  # raises if the text cannot be UTF-8
    return text


def write_atomically(path: Path, text: str) -> None:
    """Write via a temp file in the same directory, then rename.

    The grader runs the program twice and reads what it wrote; an
    atomic rename means /output/entry.txt only ever holds the
    complete line, never a half-written one.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp, path)


def main() -> None:
    write_atomically(OUTPUT, check_contract(ENTRY))


if __name__ == "__main__":
    main()
