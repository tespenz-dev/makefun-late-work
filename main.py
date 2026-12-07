"""One-line entry for a make.fun bounty.

Writes the entry line to /output/entry.txt. Deterministic: fixed text,
no randomness, no network, no time.
"""

import os

ENTRY = 'Traffic was so bad my GPS filed for early retirement halfway here.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
