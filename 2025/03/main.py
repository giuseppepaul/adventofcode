from typing import List
from pathlib import Path

INPUT_FILENAME = "input.txt"


def read_input() -> List[str]:
    path = Path(__file__).resolve().parent / INPUT_FILENAME
    content = path.read_text().strip()
    if not content:
        return []
    return content.splitlines()


def main() -> None:
    banks = read_input()
    print("Part A:", part_a(banks))
    print("Part B:", part_b(banks))


def part_a(banks: List[str]) -> int:
    res = 0

    for b in banks:
        joltage = 0
        for i, left in enumerate(b):
            for _, right in enumerate(b[i + 1 :]):
                joltage = max(joltage, int(left + right))

        res += joltage
    return res


def part_b(banks: List[str]) -> int:
    res = 0

    for b in banks:
        jolts = ""
        count = 1
        start_index = 0

        while count <= 12:
            n = "0"
            
            for i in range(start_index, len(b) - (12 - count)):
                if int(b[i]) > int(n):
                    n = b[i]
                    start_index = i + 1
            jolts += str(n)
            count += 1
        res += int(jolts)
    return res


if __name__ == "__main__":
    main()
