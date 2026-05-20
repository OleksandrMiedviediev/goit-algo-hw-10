from time import perf_counter


COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int) -> dict[int, int]:
	if amount < 0:
		raise ValueError("Amount must be non-negative")

	result: dict[int, int] = {}
	rest = amount

	for coin in COINS:
		if rest >= coin:
			count = rest // coin
			result[coin] = count
			rest -= coin * count

		if rest == 0:
			break

	return result


def find_min_coins(amount: int) -> dict[int, int]:
	if amount < 0:
		raise ValueError("Amount must be non-negative")

	if amount == 0:
		return {}

	dp = [float("inf")] * (amount + 1)
	last_coin = [-1] * (amount + 1)
	dp[0] = 0

	for current_sum in range(1, amount + 1):
		for coin in COINS:
			if coin <= current_sum and dp[current_sum - coin] + 1 < dp[current_sum]:
				dp[current_sum] = dp[current_sum - coin] + 1
				last_coin[current_sum] = coin

	result: dict[int, int] = {}
	rest = amount

	while rest > 0:
		coin = last_coin[rest]
		if coin == -1:
			raise ValueError(f"Cannot build amount {amount} from given coins")
		result[coin] = result.get(coin, 0) + 1
		rest -= coin

	return dict(sorted(result.items()))


def benchmark() -> None:
	test_amounts = [113, 1_000, 10_000, 50_000]

	print("Runtime comparison (seconds):")
	for amount in test_amounts:
		start = perf_counter()
		greedy_result = find_coins_greedy(amount)
		greedy_time = perf_counter() - start

		start = perf_counter()
		dp_result = find_min_coins(amount)
		dp_time = perf_counter() - start

		print(
			f"Amount={amount:<6} | "
			f"greedy={greedy_time:.6f}s | "
			f"dp={dp_time:.6f}s | "
			f"greedy_coins={sum(greedy_result.values())} | "
			f"dp_coins={sum(dp_result.values())}"
		)


if __name__ == "__main__":
	amount_example = 113
	print(f"Greedy for {amount_example}: {find_coins_greedy(amount_example)}")
	print(f"DP for {amount_example}: {find_min_coins(amount_example)}")
	benchmark()
