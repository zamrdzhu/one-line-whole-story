"""One Line, One Whole Story.

A tiny program with one job: write a single line that tells a whole
story to /output/entry.txt.

The line needs a character, a turn, and an ending that lands. This one
is about Elias, who kept his late wife's place at the table empty for
forty years. The turn is the night his granddaughter climbs into that
chair; the ending lands because the most ordinary request in the world
-- pass the salt -- is what finally fills the seat again. The ritual
ends not with a speech but with dinner going on.
"""

import os

# One sentence, complete arc: a keeper, a long habit, a small
# interruption, and an ending that reframes everything before it.
STORY = (
    "For forty years Elias kept his late wife's seat empty at dinner, "
    "until the night his granddaughter climbed into it and asked him "
    "to pass the salt."
)


def main() -> None:
    """Write the story line to /output/entry.txt and print it.

    The output is a fixed string: no randomness, no clock, no network,
    no input is read, so every run produces byte-identical output.
    """
    line = STORY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
