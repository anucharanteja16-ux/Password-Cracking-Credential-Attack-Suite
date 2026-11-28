
from pathlib import Path


def generate_dictionary():
    samples = [
        "Demo123",
        "Test1234",
        "Sample2026",
        "LabPassword",
        "Training@123",
        "Example123!",
        "DemoSecurity#26",
        "Practice@2026",
        "TestAccount123",
        "SamplePassword!",
        "DemoAccount",
        "TrainingLab",
        "Example2026",
        "LabTest!",
        "Sample@123"
    ]

    return sorted(set(samples))


def save_dictionary(words, filename="data/wordlist.txt"):
    path = Path(filename)

    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(
        "\n".join(words),
        encoding="utf-8"
    )

    return str(path)


if __name__ == "__main__":
    words = generate_dictionary()

    print("Dictionary generated successfully!")
    print("Total samples:", len(words))
    print("Saved to:", save_dictionary(words))
