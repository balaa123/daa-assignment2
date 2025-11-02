def multiply_matrices(A, B):
    if not A or not B or len(A[0]) != len(B):
        raise ValueError("Incompatible dimensions.")
    m, n, p = len(A), len(A[0]), len(B[0])
    C = [[0 for _ in range(p)] for __ in range(m)]
    for i in range(m):
        for k in range(n):
            aik = A[i][k]
            for j in range(p):
                C[i][j] += aik * B[k][j]
    return C
