def knapsack_bruteforce_binary(weights, values, capacity):
    n = len(weights)
    best_val, best_wt, best_set = 0, 0, tuple()
    for mask in range(1 << n):
        wt = 0
        val = 0
        items = []
        for i in range(n):
            if (mask >> i) & 1:
                wt += weights[i]
                val += values[i]
                items.append(i)
        if wt <= capacity and val > best_val:
            best_val, best_wt, best_set = val, wt, tuple(items)
    return best_val, best_wt, best_set
