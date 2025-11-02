def knapsack_bruteforce_combinations(weights, values, capacity):
    n = len(weights)
    idxs = list(range(n))
    best_val, best_wt, best_set = 0, 0, tuple()
    for k in range(n + 1):
        for c in combs(idxs, k):
            wt = sum(weights[i] for i in c)
            if wt <= capacity:
                val = sum(values[i] for i in c)
                if val > best_val:
                    best_val, best_wt, best_set = val, wt, c
    return best_val, best_wt, best_set
from q2 import combs