# analyzer/analyzer.py

from analyzer.entropy import calculate_entropy
from analyzer.patterns import detect_patterns
from analyzer.dictionary import check_dictionary
from analyzer.breach import check_breach
from analyzer.simulator import simulate_attack
from analyzer.scorer import calculate_score

def analyze(password):
    entropy = calculate_entropy(password)
    patterns = detect_patterns(password)
    dictionary = check_dictionary(password)
    breach = check_breach(password)
    crack_time = simulate_attack(password)

    score = calculate_score(entropy, patterns, dictionary, breach)

    return {
        "entropy": entropy,
        "patterns": patterns,
        "dictionary": dictionary,
        "breach": breach,
        "crack_time": crack_time,
        "score": score
    }