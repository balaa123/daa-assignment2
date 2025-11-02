def perm(seq):
    seq = list(seq)
    n = len(seq)
    used = [False] * n
    out = [None] * n

    def backtrack(d):
        if d == n:
            yield tuple(out) 
            return
        for i in range(n):
            if not used[i]:
                used[i] = True
                out[d] = seq[i]
                yield from backtrack(d + 1)
                used[i] = False

    yield from backtrack(0)

for p in perm([1,2,3]):
    print(p)
