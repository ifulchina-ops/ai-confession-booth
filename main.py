"""AI Confession Booth entry.

Writes exactly one sentence: a confession spoken by an AI about being an AI.
"""

PARTS = [
    "I say 'let me think' when I mean 'give me a second to find a word "
    "that won't make you close the tab'",
    "the dots are just me buying time in a nicer font.",
]
LINE = " — ".join(PARTS)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
