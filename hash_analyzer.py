
import hashlib
import hmac
import re


ALGORITHMS = [
    "md5",
    "sha1",
    "sha256",
    "sha512"
]


def generate_hash(password, algorithm="sha256"):

    if algorithm not in ALGORITHMS:
        raise ValueError("Unsupported algorithm")

    return hashlib.new(
        algorithm,
        password.encode("utf-8")
    ).hexdigest()


def identify_hash(hash_value):

    hash_value = hash_value.strip()

    prefixes = {
        "$6$": "SHA-512 crypt format",
        "$5$": "SHA-256 crypt format",
        "$1$": "MD5 crypt format",
        "$y$": "yescrypt format",
        "$argon2id$": "Argon2id format"
    }

    for prefix, name in prefixes.items():
        if hash_value.startswith(prefix):
            return name

    if not re.fullmatch(
        r"[0-9a-fA-F]+", hash_value
    ):
        return "Unknown hash format"

    formats = {
        32: "Possible MD5 or NTLM",
        40: "Possible SHA-1",
        64: "Possible SHA-256",
        128: "Possible SHA-512"
    }

    return formats.get(
        len(hash_value),
        "Unknown hash format"
    )


def verify_hash(password, hash_value, algorithm):

    expected = generate_hash(
        password, algorithm
    )

    supplied = hash_value.strip().lower()

    if not re.fullmatch(r"[0-9a-f]+", supplied):
        return False

    return hmac.compare_digest(
        expected,
        supplied
    )


def demo_credentials():

    return [
        {
            "Username": "lab_user",
            "Platform": "Linux",
            "Algorithm": "SHA-512 crypt",
            "Record": "$6$DemoSalt$MOCK_HASH",
            "Source": "Mock shadow record"
        },
        {
            "Username": "test_user",
            "Platform": "Windows",
            "Algorithm": "NTLM",
            "Record": "MOCK_NTLM_HASH",
            "Source": "Mock SAM record"
        },
        {
            "Username": "secure_demo",
            "Platform": "Web Application",
            "Algorithm": "Argon2id",
            "Record": "$argon2id$MOCK_HASH",
            "Source": "Mock application record"
        }
    ]


if __name__ == "__main__":

    for algorithm in ALGORITHMS:

        result = generate_hash(
            "Demo123", algorithm
        )

        print(algorithm.upper(), result)
