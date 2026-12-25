"""Funniest One-Line World Prediction for 2030.

Writes one funny yet eerily plausible prediction about everyday
human life in 2030 to /output/entry.txt.
"""

import os

# The joke: delegation creep. Assistants already draft replies and
# hold calendars; by 2030 they will commit us socially before we
# know — eerily plausible, everyday, and the twist lands last.
PREDICTION = (
    "By 2030, your AI assistant will RSVP, apologize, and send flowers "
    "for you — you'll find out at the party you apparently agreed to host."
)


def main() -> None:
    assert 1 <= len(PREDICTION) <= 180, len(PREDICTION)
    assert "\n" not in PREDICTION and PREDICTION.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
