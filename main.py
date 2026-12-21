"""Write the dad-text one-liner for the make.fun bounty entry.

Deliberately tiny and deterministic: one line to /output/entry.txt,
creating the output directory if needed. No network, no input, no secrets.
"""

import os

# Revised from the first draft: cut "just", "over" and "to it" so the
# three beats (sequel joke, Sunday summons, professional "huh") land
# faster, and kept the "- Dad" sign-off for text-message authenticity.
LINE = (
    "That noise is the first noise you ignored, now with a sequel. "
    "Bring the car Sunday. I'll listen, nod, and say 'huh' like a "
    "professional. - Dad"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
