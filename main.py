"""Write the one line about the song on repeat to /output/entry.txt."""

import pathlib

LINE = (
    '"First Love / Late Spring" by Mitski — I replay the breath before '
    '"please don\'t say you love me" in a parked car, engine off, '
    "because leaving can wait one more chorus."
)

ENTRY_NAME = "entry.txt"


def write_entry() -> None:
    target = pathlib.Path("/output") / ENTRY_NAME
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + chr(10), encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    write_entry()
