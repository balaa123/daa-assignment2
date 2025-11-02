def _dist2(a, b):
    dx = a[0] - b[0]; dy = a[1] - b[1]
    return dx*dx + dy*dy

def closest_pair(points):
    if len(points) < 2:
        return float("inf"), (None, None)

    pts_x = sorted(points)                       # sort by x
    pts_y = sorted(points, key=lambda p: p[1])   # sort by y

    def solve(px, py):
        n = len(px)
        if n <= 3:                               # brute force small sets
            best, pair = float("inf"), None
            for i in range(n):
                for j in range(i+1, n):
                    d2 = _dist2(px[i], px[j])
                    if d2 < best:
                        best, pair = d2, (px[i], px[j])
            return best, pair

        mid = n // 2
        midx = px[mid][0]
        Lx, Rx = px[:mid], px[mid:]
        Ly, Ry = [], []
        for p in py:
            (Ly if p[0] <= Lx[-1][0] else Ry).append(p)

        dl2, pairL = solve(Lx, Ly)
        dr2, pairR = solve(Rx, Ry)
        d2  = dl2 if dl2 < dr2 else dr2
        pair = pairL if dl2 < dr2 else pairR

        strip = [p for p in py if (p[0] - midx) ** 2 < d2]

        for i in range(len(strip)):
            j = i + 1
            while j < len(strip) and (strip[j][1] - strip[i][1]) ** 2 < d2:
                dd2 = _dist2(strip[i], strip[j])
                if dd2 < d2:
                    d2, pair = dd2, (strip[i], strip[j])
                j += 1
        return d2, pair

    best2, pair = solve(pts_x, pts_y)
    return best2 ** 0.5, pair
