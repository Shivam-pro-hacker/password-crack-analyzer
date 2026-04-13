# tests/test_patterns.py

from analyzer.patterns import detect_patterns

def test_common_password():
    password = "password"
    result = detect_patterns(password)
    assert "Common password" in result

def test_sequential_numbers():
    password = "abc123"
    result = detect_patterns(password)
    assert "Sequential numbers" in result

def test_repetitive_pattern():
    password = "aaaaaa"
    result = detect_patterns(password)
    assert "Repetitive pattern" in result