# utils/file_loader.py

from config import WORDLIST_PATH

def load_wordlist():
    try:
        with open(WORDLIST_PATH, "r", encoding="utf-8") as f:
            return set(line.strip().lower() for line in f)
    except FileNotFoundError:
        return set()