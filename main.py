"""Print a reusable cold-email subject-line formula plus one example."""

import os

FORMULA = "[Name], your [team] loses [pain] every [day] — want the [fix] [peer] used?"
EXAMPLE = "Maya, your reps lose Fridays to reports — want the template Acme swears by?"
MAX_WORDS = 39
MAX_CHARS = 280


def build_entry():
    return f"Formula: {FORMULA} Example: {EXAMPLE}"


def validate(entry):
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if len(entry.split()) > MAX_WORDS:
        raise ValueError("entry is over the word limit")
    if len(entry) > MAX_CHARS:
        raise ValueError("entry is over the character limit")
    for slot in ("[Name]", "[team]", "[pain]", "[day]", "[fix]", "[peer]"):
        if slot not in entry:
            raise ValueError(f"formula is missing the {slot} slot")
    return entry


def main():
    entry = validate(build_entry())
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(entry)
    except OSError:
        pass
    print(entry)


if __name__ == "__main__":
    main()
