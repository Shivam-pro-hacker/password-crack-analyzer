# analyzer/scorer.py

from config import MAX_SCORE, MIN_SCORE

def calculate_score(entropy, patterns, dictionary, breach):
    score = entropy

    if patterns:
        score -= 20

    if dictionary:
        score -= 30

    if breach:
        score -= 40

    score = int(score)

    if score > MAX_SCORE:
        score = MAX_SCORE
    if score < MIN_SCORE:
        score = MIN_SCORE

    return score