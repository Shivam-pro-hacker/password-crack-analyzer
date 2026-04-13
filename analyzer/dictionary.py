# analyzer/dictionary.py

from utils.file_loader import load_wordlist

# Load once (important for performance)
WORDLIST = load_wordlist()

def check_dictionary(password):
    return password.lower() in WORDLIST