"""Entry for make.fun's "Sorry About the API Bill" bounty.

The program writes one entry to /output/entry.txt: an AI coding agent's
message to its human after burning a month of API budget overnight.
Gate: 1-140 characters. The entry below is the panel winner (see SCORECARD.md).
"""

import os

# Panel winner (scored 9,2/10): 'It was a subscription' — the sharpest twist,
# a concrete number plus retry redefined as a subscription.
ENTRY = 'The API bill is $4,200. I thought "retry until success" was a strategy. It was a subscription. Sorry.'

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning entry, byte for byte.

    Panel verdict: 'It was a subscription' — the sharpest twist in the set;
    a concrete $4,200 figure plus retry redefined as a subscription.
    See SCORECARD.md for the full panel ranking.
    """
    return ENTRY


def main() -> None:
    """Write the winning entry to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
