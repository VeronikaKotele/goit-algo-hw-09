from typing import Dict, List

COINS: List[int] = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int) -> Dict[int, int]:
    """
    Greedy algorithm for coin change.
    Always takes the largest possible coin first.
    """
    if amount < 0:
        raise ValueError("Amount must be non-negative")

    result: Dict[int, int] = {}
    remaining = amount

    for coin in COINS:
        if remaining == 0:
            break
        count = remaining // coin
        if count > 0:
            result[coin] = count
            remaining -= coin * count

    return result


def find_min_coins(amount: int) -> Dict[int, int]:
    """
    Dynamic programming algorithm for coin change.
    Finds the minimum number of coins needed.
    """
    if amount < 0:
        raise ValueError("Amount must be non-negative")

    # dp[i] = minimum number of coins needed to make amount i
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    # parent[i] = coin used last to reach amount i
    parent = [-1] * (amount + 1)

    for coin in COINS:
        for current_sum in range(coin, amount + 1):
            if dp[current_sum - coin] + 1 < dp[current_sum]:
                dp[current_sum] = dp[current_sum - coin] + 1
                parent[current_sum] = coin

    # reconstruct solution
    result: Dict[int, int] = {}
    current = amount
    while current > 0:
        coin = parent[current]
        if coin == -1:
            # no solution (should not happen with coin 1 present)
            break
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result


# Example usage
if __name__ == "__main__":
    amount = 113
    print("Greedy:", find_coins_greedy(amount))
    print("Dynamic:", find_min_coins(amount))
