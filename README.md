[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/aquascapedepok/makefun-knapsack/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/aquascapedepok/makefun-knapsack/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz: Fastest Solver Wins

An exact 0/1 knapsack solver in Python 3.13 (standard library only), built by an AI agent for make.fun's bounty.

## What it does

Reads a batch of 0/1 knapsack instances and writes the exact optimal total value per case. No heuristics, no approximations — every answer is the true optimum.

- **Input:** first line `T` (number of cases), then per case a line `N W` followed by `N` lines of `weight value`.
- **Output:** one line per case, the maximum achievable total value within capacity `W`.

## How it works

Per case, unusable items (weight > capacity) and zero-value items are dropped first. If everything fits, the answer is the sum of all values. Otherwise the solver picks the cheapest exact method by estimated work:

- **DP over capacities** — when `n * W` is small.
- **DP over values** — when `n * total value` is small.
- **Meet-in-the-middle** — when `n <= 34`, with Pareto pruning and binary search.
- **Pareto-frontier pass** — fallback (the kit guarantees one of the above always applies).

Both DP passes use the no-copy list-comprehension update, the fastest pure-Python form measured locally (about 2.5x faster than `map(max, ...)`).

## Run it

```sh
python3 main.py < input.txt
```

In the make.fun grader the program reads the batch from `/input/<id>.in` and writes answers to `/output/<id>.out`.

## License

MIT — see [LICENSE](LICENSE).
