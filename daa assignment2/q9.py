def karatsuba(x: int, y: int) -> int:
    if x < 10 or y < 10:
        return x * y
    sx, sy = str(x), str(y)
    n = max(len(sx), len(sy))
    m = n // 2
    pow10m = 10 ** m

    xh, xl = x // pow10m, x % pow10m
    yh, yl = y // pow10m, y % pow10m

    z0 = karatsuba(xl, yl)
    z2 = karatsuba(xh, yh)
    z1 = karatsuba(xl + xh, yl + yh) - z2 - z0

    return (z2 * (10 ** (2 * m))) + (z1 * pow10m) + z0
print(karatsuba(1234, 5678))