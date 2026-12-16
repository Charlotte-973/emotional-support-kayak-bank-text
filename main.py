"""Entry for the 2 A.M. Bank Text one-liner bounty on make.fun.

The program emits a single short message, written as if the bank
account itself were texting its owner in the small hours after an
impulse buy. The output file is entry.txt inside the directory named
by MAKEFUN_OUTPUT_DIR, falling back to /output when that variable is
unset. Only the standard library is used.

Why this line: the purchase is oddly specific (a five-hundred-dollar
emotional support kayak), the setting makes it absurd (a studio flat
in landlocked Ohio), the remaining balance prices the damage, and the
last two beats turn the kayak's sole purpose -- staying afloat --
back on the account that paid for it.
"""

import os

# Shortlist that led here, each with a concrete buy and a deadpan twist:
# - a replica katana, with rent rebranded as being between apartments
# - a weighted blanket bought for a cat a fraction of its weight
# - a supposedly haunted mirror that lands the balance on 6.66
# - the kayak below, which won on specificity plus the float punchline
# - a bulk gummy-bear order that wakes a dentist somewhere smiling
# - a Bluetooth bidet the account can legally only show, not describe
# An earlier draft opened with a formal alert header; dropping it for a
# bare 2:03 AM timestamp made the voice sound like a tired account that
# has seen this exact purchase before and expects to see it again.
LINE = (
    "2:03 AM. I approved $529 for your 'emotional support kayak.' You live "
    "in a studio in Ohio. Balance: $19.03. I hope it floats. We don't."
)


def output_path() -> str:
    """Resolve where entry.txt belongs for this run."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main() -> None:
    with open(output_path(), "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
