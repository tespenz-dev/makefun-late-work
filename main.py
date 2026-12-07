"""One-line entry for the make.fun bounty "One Line Only: The Late-for-Work Excuse Contest".
Writes a single line to /output/entry.txt. Deterministic: fixed text, no randomness, no network, no time.
"""
import os
ENTRY = "Traffic was so bad my GPS filed for early retirement halfway here."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
