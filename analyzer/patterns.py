# analyzer/patterns.py

def detect_patterns(password):
    patterns = []

    lower = password.lower()

    # Common weak words
    common = ["password", "admin", "qwerty"]
    if lower in common:
        patterns.append("Common password")

    # Sequential numbers
    if "123" in password:
        patterns.append("Sequential numbers")

    # Repeated characters
    if len(set(password)) < len(password) / 2:
        patterns.append("Repetitive pattern")

    # Keyboard pattern
    if "qwerty" in lower:
        patterns.append("Keyboard pattern")

    return patterns