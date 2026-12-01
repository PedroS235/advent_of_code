from collections import Counter


def part1():
    ids = Counter()
    while True:
        line = input()
        if line == "":
            break
        id = int(line)
        ids[id] += 1

    result = 1
    for id in sorted(ids, key=lambda x: ids[x], reverse=True)[:3]:
        result *= id

    print(result)


def part2():
    ids = Counter()
    while True:
        line = input()
        if line == "":
            break
        id = int(line)
        ids[id] += 1

    result = 1
    for id in sorted(ids, key=lambda x: ids[x])[:3]:
        result *= id

    print(result)


def main():
    part2()


if __name__ == "__main__":
    main()
