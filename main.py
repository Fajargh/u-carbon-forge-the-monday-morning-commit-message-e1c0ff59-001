"""Entry for make.fun "The Monday Morning Commit Message".

Writes one sentence, in the voice of a git commit message, explaining
why production broke on Monday morning, to /output/entry.txt.

The joke: Friday's 5pm "just a config change" -- the deploy nobody
reviewed because everyone was already halfway out the door -- finally
runs into Monday's 9am traffic, the first real load of the week.
"""

import os

ENTRY = 'fix: Friday\'s 5pm "just a config change" just met Monday\'s 9am traffic'


def main() -> None:
    # The gate requires /output/entry.txt to be 1-200 UTF-8 characters.
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
