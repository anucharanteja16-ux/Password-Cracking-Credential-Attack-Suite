
def format_time(seconds):

    units = [
        ("years", 31557600),
        ("days", 86400),
        ("hours", 3600),
        ("minutes", 60),
        ("seconds", 1)
    ]

    for unit, divisor in units:

        if seconds >= divisor:
            return f"{seconds / divisor:,.2f} {unit}"

    return f"{seconds * 1000:.4f} milliseconds"


def simulate_brute_force(
    length,
    lowercase=True,
    uppercase=False,
    digits=False,
    symbols=False,
    attempts_per_second=1000,
    incremental=False
):

    charset_size = 0

    if lowercase:
        charset_size += 26

    if uppercase:
        charset_size += 26

    if digits:
        charset_size += 10

    if symbols:
        charset_size += 32

    if charset_size == 0:
        raise ValueError(
            "Select at least one character set."
        )

    if length < 1 or attempts_per_second <= 0:
        raise ValueError("Invalid simulation input.")

    if incremental:
        combinations = sum(
            charset_size ** n
            for n in range(1, length + 1)
        )
    else:
        combinations = charset_size ** length

    average_attempts = (combinations + 1) / 2

    worst_time = (
        combinations / attempts_per_second
    )

    average_time = (
        average_attempts / attempts_per_second
    )

    return {
        "Password Length": length,
        "Character Set Size": charset_size,
        "Total Combinations": combinations,
        "Average Attempts": average_attempts,
        "Attempts Per Second": attempts_per_second,
        "Average Time": format_time(average_time),
        "Worst Case Time": format_time(worst_time),
        "Average Seconds": average_time,
        "Worst Case Seconds": worst_time
    }


if __name__ == "__main__":

    result = simulate_brute_force(
        length=6,
        lowercase=True,
        digits=True
    )

    for key, value in result.items():
        print(key, ":", value)
