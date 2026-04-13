# tests/test_scorer.py

from analyzer.scorer import calculate_score

def test_score_high_entropy():
    score = calculate_score(80, [], False, False)
    assert score >= 60

def test_score_with_patterns():
    score = calculate_score(50, ["pattern"], False, False)
    assert score < 50

def test_score_with_dictionary():
    score = calculate_score(50, [], True, False)
    assert score < 50

def test_score_with_breach():
    score = calculate_score(50, [], False, True)
    assert score < 50

def test_score_limits():
    score = calculate_score(200, [], False, False)
    assert score <= 100

    score = calculate_score(-50, [], False, False)
    assert score >= 0