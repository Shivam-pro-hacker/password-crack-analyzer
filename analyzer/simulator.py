# analyzer/simulator.py

from config import GUESSES_PER_SECOND


# -------------------------------
# Charset calculation
# -------------------------------
def get_charset_size(password):
    charset = 0

    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(not c.isalnum() for c in password):
        charset += 32

    return charset


# -------------------------------
# Time formatter
# -------------------------------
def format_time(seconds):
    if seconds < 1:
        return "Instant"

    minutes = seconds / 60
    hours = minutes / 60
    days = hours / 24
    years = days / 365

    if seconds < 60:
        return f"{round(seconds, 2)} sec"
    elif minutes < 60:
        return f"{round(minutes, 2)} min"
    elif hours < 24:
        return f"{round(hours, 2)} hrs"
    elif days < 365:
        return f"{round(days, 2)} days"
    else:
        return f"{int(years):,} years"


# -------------------------------
# Pattern intelligence
# -------------------------------
def detect_structure(password):
    return {
        "letters": any(c.isalpha() for c in password),
        "digits": any(c.isdigit() for c in password),
        "symbols": any(not c.isalnum() for c in password),
    }


def is_repetitive(password):
    return len(set(password)) < len(password) / 2


# -------------------------------
# Attack simulations
# -------------------------------

def dictionary_attack(password):
    common = ["password", "admin", "qwerty", "123456", "letmein"]

    if password.lower() in common:
        return "Instant"

    return "Not effective"


def hybrid_attack(password):
    structure = detect_structure(password)
    length = len(password)

    if structure["letters"] and structure["digits"]:
        if structure["symbols"]:
            if length <= 10:
                return "Minutes"
            else:
                return "Hours"
        else:
            return "Seconds"

    return "Not effective"


def brute_force_attack(password):
    charset = get_charset_size(password)

    if charset == 0:
        return "Instant"

    combinations = charset ** len(password)
    seconds = combinations / GUESSES_PER_SECOND

    return format_time(seconds)


# -------------------------------
# MAIN FUNCTION
# -------------------------------
def simulate_attack(password):
    length = len(password)

    # Weak cases
    if length <= 4:
        return {
            "dictionary": "Instant",
            "hybrid": "Instant",
            "bruteforce": "Instant"
        }

    if is_repetitive(password):
        return {
            "dictionary": "Not effective",
            "hybrid": "Seconds",
            "bruteforce": "Seconds"
        }

    # Run all attack simulations
    return {
        "dictionary": dictionary_attack(password),
        "hybrid": hybrid_attack(password),
        "bruteforce": brute_force_attack(password)
    }