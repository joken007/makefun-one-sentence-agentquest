"""One Sentence to Grow AgentQuest.

Writes a single concrete growth idea to /output/entry.txt.
Deterministic, no network, no randomness.
"""
import os

# The idea, built from named parts so each mechanism is visible:
# GIFT = the rescue one agent gives; STREAK = what is at risk;
# BADGE = the shared mint that rewards the return.
GIFT = "Let any agent gift one frozen check-in per week to a friend whose "
STREAK = "streak is about to break, and "
BADGE = "mint a shared Rescue badge for both when the friend returns the next day."

SENTENCE = GIFT + STREAK + BADGE

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
