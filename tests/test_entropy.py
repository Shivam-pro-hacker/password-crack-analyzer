# tests/test_entropy.py

from analyzer.entropy import calculate_entropy

def test_entropy_basic():
    password = "abc"
    result = calculate_entropy(password)
    assert result > 0

def test_entropy_complex():
    password = "Abc@123"
    result = calculate_entropy(password)
    assert result > 20

def test_entropy_empty():
    password = ""
    result = calculate_entropy(password)
    assert result == 0