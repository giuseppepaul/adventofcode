from functools import reduce
from typing import List, Tuple
from pathlib import Path

INPUT_FILENAME = "input.txt"


def read_input() -> str:
    path = Path(__file__).resolve().parent / INPUT_FILENAME
    return path.read_text()


def main() -> None:
    content = read_input()
    print("Result A:", part_a(content))
    print("Result B:", part_b(content))


def part_a(inpt: str) -> int:
    content: List[List[str]] = list(
        map(lambda x: x.split(), inpt.split("\n"))
    )
    res = 0

    for i in range(len(content[0])):
        vals = list(map(lambda x, i=i: x[i], content))
        nums = vals[0:-1]
        op = vals[-1]

        sum_str = op.join(nums)
        res += eval(sum_str)

    return res


def part_b(inpt: str) -> int:
    data: List[str] = inpt.splitlines()
    char_count = len(data[0]) - 1
    nums: List[List[str]] = []
    total = 0

    # range over the count backwards
    for i in range(char_count, -1, -1):
        nums.append([])
        # loop each item in the content list using the count i
        for row in enumerate(data):
            item = row[1][i]
            # skip spaces
            if item == " ":
                continue
            # if it's a number add it to an array
            if item.isnumeric():
                nums[-1].append(item)
            else:
                calc = []
                # its an op
                for col in nums:
                    if len(col) > 0:
                        calc.append("".join(col))

                total += eval(item.join(calc))
                # reset
                nums = []

    return total


if __name__ == "__main__":
    main()
