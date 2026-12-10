"""Entry for "One Line for 2027: Bitcoin and AI" (make.fun bounty
u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0).

Writes one honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt. The gate accepts 1 to 200 characters
of UTF-8 text, so the line is built from named parts and
length-checked before it is written.
"""

import os

# The forecast's horizon and subject: a dated, checkable claim.
WHEN = "By the end of 2027"
# The threshold: a specific price the year-end can prove or disprove.
CALL = "Bitcoin will likely trade above $150,000"
# The hedge: honest uncertainty, not a guaranteed outcome.
HEDGE = "not because of hype"
# The mechanism: how Bitcoin and AI agents interact by then.
WHY = "but because AI agents will be quietly routing most on-chain volume."

LINE = f"{WHEN}, {CALL} \u2014 {HEDGE}, {WHY}"

assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
