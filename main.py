"""Cheeseburger, Wrap It Warm: a one-line classic cheeseburger recipe."""

import os

ENTRY_TEXT = (
    "Toast a soft bun, sear a salted beef patty, melt American cheese over it, "
    "then add pickles, diced onion, ketchup and mustard—"
    "wrap it warm for one minute."
)


def write_entry() -> str:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return ENTRY_TEXT


if __name__ == "__main__":
    print(write_entry())
