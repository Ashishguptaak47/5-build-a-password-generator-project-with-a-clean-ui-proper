import pytest
from generator.engine import generate_password, calculate_strength

def test_password_length():
    """Assert that password generator respects requested length limits."""
    for length in [8, 16, 32, 64]:
        password = generate_password(length=length)
        assert len(password) == length

def test_character_exclusions():
    """Ensure disabled categories do not leak into final generated password."""
    # Exclude all except digits
    password = generate_password(length=20, use_upper=False, use_lower=False, use_digits=True, use_symbols=False)
    assert password.isdigit()

    # Exclude all except letters
    password = generate_password(length=20, use_upper=True, use_lower=True, use_digits=False, use_symbols=False)
    assert password.isalpha()

def test_similar_character_omission():
    """Verify that requested excluded similar symbols do not show up."""
    similar_chars = set("l1Io0O")
    for _ in range(100):
        password = generate_password(length=30, exclude_similar=True)
        assert not any(char in similar_chars for char in password)

def test_strength_estimator():
    """Validate logic of rating passwords of different design patterns."""
    # Very Weak/Empty Case
    fraction, label, _ = calculate_strength("")
    assert label == "Empty"
    
    # Strong Case
    _, strong_label, _ = calculate_strength("P@ssw0rd1234Secure_!")
    assert strong_label in ["Strong", "Very Strong"]
