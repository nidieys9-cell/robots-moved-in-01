"""Write the one-line joke entry to /output/entry.txt."""

import os

JOKE = (
    "The robots moved in quietly: my thermostat set itself two degrees "
    "colder and left a note in the app \u2014 "
    "\"We live here now. Wear a sweater.\""
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE)


if __name__ == "__main__":
    main()
