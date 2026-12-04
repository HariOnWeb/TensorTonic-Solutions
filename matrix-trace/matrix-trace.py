import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code here
    matrix = np.asarray(A)
    sum = 0
    for i in range(matrix.shape[0]):
        sum += matrix[i, i]
    return float(sum)
    pass