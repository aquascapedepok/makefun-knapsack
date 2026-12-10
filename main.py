"""0/1 Knapsack Blitz: Fastest Solver Wins -- Python 3.13, standard library only.

Reads a batch of 0/1 knapsack instances and writes the exact optimal total
value per case.

Grader mode: read the batch from /input/<id>.in, write answers to
/output/<id>.out. Fallback: read from stdin, write answers to stdout.
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override the grader directories
for local testing.

Method per case (n = usable items, weight <= W, value > 0):
  - n == 0 -> 0; total usable weight <= W -> sum of values (all fit).
  - Otherwise pick the cheapest exact method by estimated work:
    DP over capacities (n * W cells), DP over values (n * total value
    cells), or meet in the middle (n <= 34). A Pareto-frontier pass is the
    fallback if no method qualifies (the kit guarantees one always does).
Both DPs use the no-copy list-comprehension update, the fastest pure-Python
form measured locally (about 2.5x faster than map(max, ...) here).
"""

import os
import sys
from bisect import bisect_right

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def dp_capacity(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[W]


def dp_value(items, W, total_v):
    INF = 1 << 62
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], dp)]
    for i in range(total_v, -1, -1):
        if dp[i] <= W:
            return i
    return 0


def meet_in_middle(items, W):
    half = len(items) // 2
    left, right = items[:half], items[half:]

    def gen(part):
        res = [(0, 0)]
        for w, v in part:
            res += [(ww + w, vv + v) for ww, vv in res if ww + w <= W]
        return res

    L = gen(left)
    R = gen(right)
    R.sort()
    rw = []
    rv = []
    best = -1
    for w, v in R:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in L:
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def pareto(items, W):
    states = [(0, 0)]
    for w, v in items:
        new = [(ww + w, vv + v) for ww, vv in states if ww + w <= W]
        merged = sorted(states + new)
        pruned = []
        best = -1
        for ww, vv in merged:
            if vv > best:
                best = vv
                pruned.append((ww, vv))
        states = pruned
    return states[-1][1] if states else 0


def solve_case(raw_items, W):
    items = [(w, v) for w, v in raw_items if w <= W and v > 0]
    n = len(items)
    if n == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    options = []
    if W <= 2_000_000:
        cap_work = n * (W + 1)
        if cap_work <= 3_000_000:
            options.append((cap_work, 0))
    val_work = n * (total_v + 1)
    if total_v <= 2_000_000 and val_work <= 3_000_000:
        options.append((val_work, 1))
    if n <= 34:
        options.append(((1 << (n // 2 + 1)) * 6, 2))
    if not options:
        return pareto(items, W)
    options.sort()
    method = options[0][1]
    if method == 0:
        return dp_capacity(items, W)
    if method == 1:
        return dp_value(items, W, total_v)
    return meet_in_middle(items, W)


def solve_nums(nums):
    t = nums[0]
    idx = 1
    out = []
    for _ in range(t):
        n, W = nums[idx], nums[idx + 1]
        idx += 2
        raw = []
        for _ in range(n):
            raw.append((nums[idx], nums[idx + 1]))
            idx += 2
        out.append(str(solve_case(raw, W)))
    return out


def main():
    in_files = []
    if os.path.isdir(INPUT_DIR):
        in_files = [f for f in os.listdir(INPUT_DIR) if f.endswith(".in")]
    if in_files:
        in_name = sorted(in_files)[0]
        with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
            data = f.read().split()
        out = solve_nums(list(map(int, data)))
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        out_name = in_name[:-3] + ".out"
        with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
            f.write("\n".join(out) + ("\n" if out else ""))
    else:
        data = sys.stdin.buffer.read().split()
        if not data:
            return
        out = solve_nums(list(map(int, data)))
        sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
