import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    R, C = len(A), len(A[0])
    res = [[0]*R for _ in range(C)]
    for r in range(R):
        for c in range(C):
            res[c][r] = A[r][c]
    return np.asarray(res)
