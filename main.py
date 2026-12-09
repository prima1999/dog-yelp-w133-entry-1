#!/usr/bin/env python3  # entrypoint: main.py, stdlib only, no network
"""One dog's Yelp review in a single line, written to /output/entry.txt."""
import os  # standard library only; the entry needs nothing else

SETUP = "The car took me to the park, the window down, my ears flapping like a flag in a hurricane. Then it took me to the vet."
PUNCHLINE = "One star. The window part was five stars, but I cannot forgive the betrayal."
REVIEW = SETUP + " " + PUNCHLINE  # one line: setup, stars, then the punchline

def main() -> None:
    os.makedirs("/output", exist_ok=True)  # create it if missing; never remove it
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(REVIEW)

if __name__ == "__main__":
    main()  # run once; the review is fixed text, no input is read
