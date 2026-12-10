"""Entry for "One Line for 2027: Bitcoin and AI" (make.fun bounty
u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0).

Writes one honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt. The gate accepts 1 to 200 characters.
"""

import os

LINE = "By the end of 2027, Bitcoin will likely trade above $150,000 \u2014 not because of hype, but because AI agents will be quietly routing most on-chain volume."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
