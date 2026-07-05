import random
import string

def generate_password(
    length=16,
    use_upper=True,
    use_lower=True,
    use_digits=True,
    use_symbols=True,
    exclude_similar=False
):
    """Generates a secure password based on provided specifications."""
    # Create character pools
    upper = "ABCDEFGHJKLMNPQRSTUVWXYZ" if exclude_similar else string.ascii_uppercase
    lower = "abcdefghijkmnopqrstuvwxyz" if exclude_similar else string.ascii_lowercase
    digits = "23456789" if exclude_similar else string.digits
    symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"

    pool = ""
    mandatory = []

    if use_upper:
        pool += upper
        mandatory.append(random.choice(upper))
    if use_lower:
        pool += lower
        mandatory.append(random.choice(lower))
    if use_digits:
        pool += digits
        mandatory.append(random.choice(digits))
    if use_symbols:
        pool += symbols
        mandatory.append(random.choice(symbols))

    if not pool:
        return ""

    # If length is less than selected attributes, truncate standard guarantees
    if length < len(mandatory):
        mandatory = mandatory[:length]
        remaining_len = 0
    else:
        remaining_len = length - len(mandatory)

    # Generate remaining characters using cryptographically secure random decisions
    crypt_rand = random.SystemRandom()
    generated = [crypt_rand.choice(pool) for _ in range(remaining_len)]
    
    final_list = mandatory + generated
    crypt_rand.shuffle(final_list)
    return "".join(final_list)

def calculate_strength(password):
    """Calculates a password security score (0 to 5) and returns UI specs."""
    if not password:
        return 0.0, "Empty", "#7F8C8D"

    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)

    types_count = sum([has_upper, has_lower, has_digit, has_special])

    # Strength metric points
    score = 0
    if length >= 8: score += 1
    if length >= 12: score += 1
    if length >= 16: score += 1
    if types_count >= 3: score += 1
    if types_count == 4: score += 1

    # Map score to UI feedback
    if score <= 1:
        return 0.2, "Weak", "#E74C3C"      # Red
    elif score <= 3:
        return 0.5, "Medium", "#F39C12"    # Orange
    elif score == 4:
        return 0.8, "Strong", "#2ECC71"    # Green
    else:
        return 1.0, "Very Strong", "#1ABC9C" # Turquoise
