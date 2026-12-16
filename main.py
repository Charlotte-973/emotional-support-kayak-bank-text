"""2 A.M. Bank Text: One Liner — make.fun entry.

Writes one line, in the bank account's own voice, to entry.txt in
$MAKEFUN_OUTPUT_DIR when set, else /output. Stdlib only.

Revision note (submit session): kept the chosen line byte-for-byte;
only hardened the write path (explicit newline-free output, parent
directory creation) and documented why the line works — a specific
purchase and price, a studio in Ohio that makes a kayak absurd, a
balance that lands the damage, and a closing punch that ties the
kayak's one job (floating) to the account's own state.
"""

import os

# Candidates considered (specific purchase + deadpan account voice + twist):
# 1. Replica katana $847, telling rent you're "between apartments" now.
# 2. $312 weighted blanket for a 9-pound cat; "I am just a number now."
# 3. $189 "haunted" eBay mirror; balance lands on $6.66.
# 4. $529 "emotional support kayak" for a studio apartment in Ohio. <- pick
# 5. 40 lbs of gummy bears; somewhere a dentist woke up smiling.
# 6. $1,204 Bluetooth bidet; "legally I can only show you this."
# Revised from the "Alert: ... Paddle responsibly." draft: first-person
# account voice, a 2:03 AM timestamp, and a closing punch that ties the
# kayak's one job (floating) to the account's current state.
LINE = (
    "2:03 AM. I approved $529 for your 'emotional support kayak.' You live "
    "in a studio in Ohio. Balance: $19.03. I hope it floats. We don't."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
