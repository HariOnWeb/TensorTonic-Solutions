import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A = np.asarray(A)
    # ans = np.zeros((matrix.shape[1], matrix.shape[0]))
    # print(ans.shape)
    # for i in range(ans.shape[0]):
    #     for j in range(ans.shape[1]):
    #         ans[i, j] = matrix[j, i]
    # return ans
    n, m = A.shape
    T = np.zeros((m, n), dtype = A.dtype)
    for i in range(n):
        for j in range(m):
            T[j, i] = A[i, j]
    return T