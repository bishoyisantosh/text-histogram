"""Show a bar for each character, including spaces."""
import sys
from collections import Counter

SAMPLE = "banana"


def solve(text):
    return '\n'.join(f"{ch!r} {'#' * count}" for ch, count in Counter(text).most_common())


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
