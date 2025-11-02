def combs(seq, k):
    seq = list(seq)
    n = len(seq)
    if k < 0 or k > n:
        return
    out = [None] * k

    def backtrack(start, d):
        if d == k:
            yield tuple(out)
            return
        # i can go up to n - (k - d)
        for i in range(start, n - (k - d) + 1):
            out[d] = seq[i]
            yield from backtrack(i + 1, d + 1)

    yield from backtrack(0, 0)

    for c in combs("ABCDE", 3):
        print(c)