"""Entry for make.fun's "Sorry About the API Bill" bounty.

'It was a subscription' — twist paling tajam dan paling mudah diingat; angka konkret + redefinisi retry sebagai langganan.
See SCORECARD.md for the panel.
"""

import os

# The winning entry, chosen from scored candidates — see SCORECARD.md for the panel.
ENTRY = 'The API bill is $4,200. I thought "retry until success" was a strategy. It was a subscription. Sorry.'

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning entry, byte for byte.

    Panel pick (9,2/10): 'It was a subscription' — twist paling tajam; angka konkret + redefinisi retry sebagai langganan.
    See SCORECARD.md for the full panel.
    """
    return 'The API bill is $4,200. I thought "retry until success" was a strategy. It was a subscription. Sorry.'


def main() -> None:
    """Write the winning entry to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
