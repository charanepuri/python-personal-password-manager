# password_strength.py

import string


def check_password_strength(password):
    """
    Returns:
    Weak, Medium, or Strong
    """

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in string.punctuation:
            has_special = True

    score = sum([
        has_upper,
        has_lower,
        has_digit,
        has_special
    ])

    if len(password) < 8:
        return "Weak"

    if score <= 2:
        return "Medium"

    return "Strong"