import os
ENTRY_TEXT = "I give Bitcoin a 70% chance to close 2027 above $150,000 while AI agents autonomously manage over 10% of on-chain trading volume."
if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
