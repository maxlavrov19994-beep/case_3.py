import sys


def sum_negative_between_min_max(a):
    if not a:
        return 0

    max_index = a.index(max(a))
    min_index = a.index(min(a))

    left = min(max_index, min_index) + 1
    right = max(max_index, min_index)

    result = 0
    for value in a[left:right]:
        if value < 0:
            result += value

    return result


def main():
    data = list(map(int, sys.stdin.read().split()))

    if not data:
        return

    n = data[0]
    a = data[1:1 + n]

    print(sum_negative_between_min_max(a))


if __name__ == "__main__":
    main()
