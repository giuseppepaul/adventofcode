from typing import List
from pathlib import Path

INPUT_FILENAME = "input.txt"

directions = [
    (-1, 0),  # up
    (1, 0),  # down
    (0, -1),  # left
    (0, 1),  # right
    (-1, -1),  # up-left
    (-1, 1),  # up-right
    (1, -1),  # down-left
    (1, 1),  # down-right
]


def read_input() -> List[List[str]]:
    path = Path(__file__).resolve().parent / INPUT_FILENAME
    content = path.read_text().strip()
    if not content:
        return []
    grid = []
    for line in content.splitlines():
        grid.append(list(line))
    return grid


def main() -> None:
    grid = read_input()
    print("Part A:", part_a(grid))

    accumulated = 0
    while True:
        result = part_b(grid)
        accumulated += result["count"]
        grid = result["grid"]
        if result["count"] == 0:
            break
    print("Part B:", accumulated)


def part_a(grid: List[List[str]]) -> int:
    accessible_count = 0
    height = len(grid)
    width = len(grid[0])

    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell != "@":
                continue
            adjacent_count = 0
            for dy, dx in directions:
                ny, nx = y + dy, x + dx
                if 0 <= ny < height and 0 <= nx < width and grid[ny][nx] == "@":
                    adjacent_count += 1
            if adjacent_count < 4:
                accessible_count += 1
    return accessible_count


def part_b(grid: List[List[str]]):
    accessible_count = 0
    height = len(grid)
    width = len(grid[0])

    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell != "@":
                continue
            adjacent_count = 0
            for dy, dx in directions:
                ny, nx = y + dy, x + dx
                if 0 <= ny < height and 0 <= nx < width and grid[ny][nx] == "@":                    
                    adjacent_count += 1
            if adjacent_count < 4:
                grid[y][x] = "."
                accessible_count += 1
    
    
    return {"count": accessible_count, "grid": grid}


if __name__ == "__main__":
    main()
