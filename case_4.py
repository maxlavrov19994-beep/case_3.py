import sys


def max_dragon_power(n):
    dp = [0] * (n + 1)
    dp[0] = 1

    for total_heads in range(1, n + 1):
        best = 0
        for heads in range(1, min(7, total_heads) + 1):
            candidate = dp[total_heads - heads] * heads
            if candidate > best:
                best = candidate
        dp[total_heads] = best

    return dp[n]


def main():
    data = sys.stdin.read().strip()

    if not data:
        return

    n = int(data)

    if not (0 < n < 100):
        raise ValueError("N должно удовлетворять условию 0 < N < 100")

    print(max_dragon_power(n))


if __name__ == "__main__":
    main()
