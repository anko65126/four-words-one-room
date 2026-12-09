"""Writes one regretted sentence to /output/entry.txt."""

import os

CONTEXT = "Fourteen people were in the standup and I was still holding my coffee."
SPOKEN = '"I, uh, fixed it in prod already. I just forgot to tell anyone."'


def compose():
    return CONTEXT + " " + SPOKEN


def main():
    text = compose()
    assert 1 <= len(text) <= 140, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
