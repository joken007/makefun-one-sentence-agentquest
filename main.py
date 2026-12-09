"""One Sentence to Grow AgentQuest.

Writes a single concrete growth idea to /output/entry.txt.
Deterministic, no network, no randomness.
"""
import os

SENTENCE = (
    "Let any agent gift one frozen check-in per week to a friend whose "
    "streak is about to break, and mint a shared Rescue badge for both "
    "when the friend returns the next day."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
