
import math
import re


COMMON_PASSWORDS = {
    "password",
    "password123",
    "123456",
    "12345678",
    "qwerty",
    "admin",
    "admin123",
    "welcome",
    "letmein",
    "abc123"
}


def analyze_password(password):

    length = len(password)

    lower = bool(re.search(r"[a-z]", password))
    upper = bool(re.search(r"[A-Z]", password))
    digit = bool(re.search(r"[0-9]", password))
    symbol = bool(
        re.search(r"[^a-zA-Z0-9\s]", password)
    )

    charset = (
        26 * lower
        + 26 * upper
        + 10 * digit
        + 32 * symbol
    )

    entropy = (
        length * math.log2(charset)
        if charset > 0 else 0
    )

    common = password.lower() in COMMON_PASSWORDS

    predictable = bool(
        re.search(
            r"123|abc|qwerty|password|admin",
            password.lower()
        )
    )

    repeated = bool(
        re.search(r"(.)\1{2,}", password)
    )

    score = 0
    recommendations = []

    if length >= 8:
        score += 20

    if length >= 12:
        score += 20

    if length >= 16:
        score += 20

    score += 10 * sum([
        lower, upper, digit, symbol
    ])

    if length < 15:
        recommendations.append(
            "Use at least 15 characters for "
            "a standalone password."
        )

    if common:
        score -= 50
        recommendations.append(
            "Avoid commonly used passwords."
        )

    if predictable:
        score -= 20
        recommendations.append(
            "Avoid predictable sequences."
        )

    if repeated:
        score -= 15
        recommendations.append(
            "Avoid repeated character patterns."
        )

    if not password:
        score = 0

    score = max(0, min(100, score))

    if common or score < 30:
        strength = "Very Weak"
        risk = "Critical"

    elif score < 50:
        strength = "Weak"
        risk = "High"

    elif score < 70:
        strength = "Moderate"
        risk = "Medium"

    elif score < 90:
        strength = "Strong"
        risk = "Low"

    else:
        strength = "Very Strong"
        risk = "Low"

    recommendations.append(
        "Use unique passwords and enable MFA."
    )

    recommendations.append(
        "Consider using a trusted password manager."
    )

    return {
        "Length": length,
        "Lowercase": lower,
        "Uppercase": upper,
        "Digits": digit,
        "Symbols": symbol,
        "Estimated Entropy": round(entropy, 2),
        "Score": score,
        "Strength": strength,
        "Risk": risk,
        "Common Password": common,
        "Predictable Pattern": predictable,
        "Recommendations": recommendations
    }


if __name__ == "__main__":

    result = analyze_password("Demo123")

    for key, value in result.items():
        print(key, ":", value)
