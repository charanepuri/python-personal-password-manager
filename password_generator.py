# password_generator.py

import random
import string


def generate_password(length=12):
    """Generate a strong random password."""

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = "".join(
        random.choice(characters)
        for _ in range(length)
    )

    return password