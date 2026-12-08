from pathlib import Path
from collections import Counter
import sys
assert sys.version_info >= (3, 10), f"Need Python 3.10+, got {sys.version}"

HERE = Path(__file__).parent


def parse(text: str):
    """Turn the raw input into whatever shape the puzzle needs."""
    lines = text.strip().splitlines()
    return lines


def part1(data):
    counts = Counter(data)
    # print(counts.most_common(5))
    sorted(counts.items(), key=lambda p: p[1])
    print(counts)
    return None


def part2(data):
    # TODO: unlocked after part 1 is solved
    return None


if __name__ == "__main__":
    # Usage: python solution.py          -> runs on input.txt
    #        python solution.py example  -> runs on example.txt
    name = "example.txt" if "example" in sys.argv else "input.txt"
    data = parse((HERE / name).read_text())

    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
