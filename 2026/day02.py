from collections import Counter

colors_ = ["r", "o", "y", "g", "b", "v"]
colors = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def find_distance(f, to):
    if f == to:
        return 6
    distance = colors[to] - colors[f]
    if distance < 0:
        return 6 + distance
    return distance


def part1():
    while True:
        try:
            program = input()

            head = "r"
            distance = 0
            for waypoint in program:
                distance += find_distance(head, waypoint)
                head = waypoint
            print(distance)
        except EOFError:
            break


def part2():
    while True:
        try:
            program = input()
            available = Counter(program)
            rearranged = ""

            head = "r"
            distance = 0
            while len(available) > 0:
                if head in available:
                    rearranged += head
                    available[head] -= 1
                    if available[head] == 0:
                        available.pop(head)
                else:
                    count = 1
                    while True:
                        c = colors_[colors[head] - count]
                        if c in available:
                            head = c
                            break
                        count += 1
            head = "r"
            distance = 0
            for waypoint in rearranged:
                distance += find_distance(head, waypoint)
                head = waypoint
            print(distance)
        except EOFError:
            break


def main():
    # part1()
    part2()


if __name__ == "__main__":
    main()
