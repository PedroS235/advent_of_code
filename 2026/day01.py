from collections import Counter
from functools import reduce
import operator


def part1():
    ids = Counter()
    while True:
        line = input()
        if line == "":
            break
        id = int(line)
        ids[id] += 1

    print(
        reduce(
            lambda acc, x: acc * x,
            sorted(ids, key=lambda x: ids[x], reverse=True)[:3],
            1,
        )
    )


def part2():
    ids = Counter()
    while True:
        line = input()
        if line == "":
            break
        id = int(line)
        ids[id] += 1

    print(reduce(operator.mul, sorted(ids, key=lambda x: ids[x])[:3], 1))


def main():
    # part1()
    part2()


if __name__ == "__main__":
    main()
