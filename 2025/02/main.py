from pathlib import Path
from typing import List, Tuple
import re

INPUT_FILENAME = "input.txt"


def read_input() -> List[Tuple[str, str]]:
    path = Path(__file__).resolve().parent / INPUT_FILENAME
    content = path.read_text().strip()
    if not content:
        return []
    pairs: List[Tuple[str, str]] = []
    for item in content.split(","):
        a, b = item.split("-", 1)
        pairs.append((a, b))
    return pairs


def main() -> None:
    ids = read_input()
    total1 = 0
    total2 = 0
    regex1 = re.compile(r"^(\d+?)\1$")
    regex2 = re.compile(r"^(\d+?)\1+$")

    for a, b in ids:
        for i in range(int(a), int(b) + 1):
            if regex1.match(str(i)):
                total1 += i
            if regex2.match(str(i)):
                total2 += i

    print(f"Part A: {total1}")
    print(f"Part B: {total2}")


if __name__ == "__main__":
    main()
