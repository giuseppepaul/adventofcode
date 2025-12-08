from typing import List, Tuple
from pathlib import Path

INPUT_FILENAME = "input.txt"


def read_input() -> Tuple[List[str], List[str]]:
    path = Path(__file__).resolve().parent / INPUT_FILENAME
    content = path.read_text().strip()
    ranges, ids = content.split("\n\n")
    return ranges.split("\n"), ids.splitlines()


def main() -> None:
    ranges, ids = read_input()
    print("Part A:", part_a(ranges, ids))
    print("Part B:", part_b(ranges))


def part_a(ranges: List[str], ids: List[str]) -> int:
    count = 0

    for _id in ids:
        fresh = False
        for r in ranges:
            start, end = map(int, r.split("-"))
            if start <= int(_id) <= end:
                fresh = True
                break

        if fresh:
            count += 1

    return count


def part_b(ranges: List[str]) -> int:
    fresh = 0
    sorted_ranges: List[Tuple[int, int]] = []
    for item in ranges:
        a, b = item.split("-")
        sorted_ranges.append((int(a), int(b)))
    sorted_ranges.sort(key=lambda x: x[0])

    for r in merge_ranges(sorted_ranges, 0, []):
        start, end = r
        fresh += end + 1 - start

    return fresh


def merge_ranges(
    ranges: List[Tuple[int, int]], indx: int, merged_ranges: List[Tuple[int, int]]
) -> List[Tuple[int, int]]:
    start, end = ranges[indx]
    merged_ranges.append((start, end))

    if len(ranges) <= indx + 1:
        return merged_ranges

    for i, curr in enumerate(ranges[indx + 1 :], start=indx + 1):
        next_start, next_end = curr

        if next_start <= end:
            end = max(end, next_end)
            merged_ranges[-1] = (start, end)
        else:
            return merge_ranges(ranges, i, merged_ranges)

    return merged_ranges

if __name__ == "__main__":
    main()
