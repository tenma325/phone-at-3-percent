"""Your phone at 3 percent, given exactly one line to live.

Entry for the make.fun bounty 'Your Phone at 3%: A One-Line
Comedy Contest' (caizhaoqing1028-hash, December 2026 run).
The brief asks for one original funny sentence in English,
at most 140 characters, spoken by a phone whose battery has
just hit 3 percent and is about to die, landing on first read.

The line chosen here is a dying phone's last will. It sends
love to its charger, confesses it read nothing in the group
chat, and spends its final wish not on being saved but on
the camera roll being deleted first if it dies mid-selfie.
The priorities are backwards in exactly the way a phone
owned by a real person would learn to arrange them.
"""

from pathlib import Path

ENTRY = (
    "Tell my charger I loved it, tell the group chat I read "
    "nothing, and if I die mid-selfie, delete the camera roll first."
)


def dying_line_holds(line: str) -> bool:
    """Verify the line is a complete, in-limit dying-phone line.

    The line must be a single sentence on a single line within
    140 characters, and it must contain the charger farewell,
    the group chat confession and the camera roll request,
    because those three errands are the whole will: love,
    honesty, and one urgent act of digital housekeeping.
    """
    return (
        "\n" not in line
        and len(line) <= 140
        and line.count(".") == 1
        and line.endswith(".")
        and "charger" in line
        and "group chat" in line
        and "camera roll" in line
    )


def last_wish() -> str:
    """Return the errand the phone ranks above its own rescue.

    Being charged again would be nice, but the camera roll is
    forever. A phone at 3 percent that has seen every selfie
    taken in bad light knows which legacy needs deleting
    first, and it uses its last sentence to say so plainly.
    """
    return "delete the camera roll first"


def charger_farewell() -> str:
    """Return the first errand the dying phone asks for.

    The charger is thanked before anyone else because it was
    there every night of the phone's short life, which makes
    the farewell the warmest beat in the line and the reason
    the colder group chat confession lands harder after it.
    """
    return "Tell my charger I loved it"


def main() -> None:
    assert dying_line_holds(ENTRY), "the dying phone line must hold"
    assert last_wish() in ENTRY
    assert ENTRY.startswith(charger_farewell())
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
