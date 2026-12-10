import math
import sys

WORDLIST_FILE = "wordlist_2d120.txt"
ENTROPY_PER_WORD = math.log2(14400)  # ~13.81 bits

def load_wordlist(path):
    mapping = {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split("\t")
                if len(parts) == 2:
                    mapping[parts[0]] = parts[1]
    except FileNotFoundError:
        print(f"Error: '{path}' not found. Generate the re-indexed wordlist first.")
        sys.exit(1)
    return mapping

def parse_roll(raw):
    # Accepts formats like "42-119", "42 119", "42,119", or "042-119"
    cleaned = raw.replace(",", " ").replace("-", " ").split()
    if len(cleaned) != 2:
        return None
    try:
        d1, d2 = int(cleaned[0]), int(cleaned[1])
        if 1 <= d1 <= 120 and 1 <= d2 <= 120:
            return f"{d1:03d}-{d2:03d}"
    except ValueError:
        pass
    return None

def main():
    words = load_wordlist(WORDLIST_FILE)
    passphrase = []

    print("2d120 Diceware Lookup")
    print("Enter rolls as 'D1-D2' or 'D1 D2' (1–120). Press Enter on a blank line when done.\n")

    while True:
        raw = input(f"Roll #{len(passphrase) + 1}: ").strip()
        if not raw:
            break
        if raw.lower() in ("undo", "u") and passphrase:
            removed = passphrase.pop()
            print(f"  Removed '{removed}'\n")
            continue

        key = parse_roll(raw)
        if not key or key not in words:
            print("  Invalid roll. Enter two numbers between 1 and 120 (e.g., 14-108).\n")
            continue

        word = words[key]
        passphrase.append(word)
        bits = len(passphrase) * ENTROPY_PER_WORD
        print(f"  [{key}] -> {word}  ({len(passphrase)} words | ~{bits:.1f} bits)\n")

    if passphrase:
        print("-" * 50)
        print("Passphrase (hyphenated):", "-".join(passphrase))
        print("Passphrase (spaced):    ", " ".join(passphrase))
        print(f"Total Entropy:           ~{len(passphrase) * ENTROPY_PER_WORD:.2f} bits")

if __name__ == "__main__":
    main()
