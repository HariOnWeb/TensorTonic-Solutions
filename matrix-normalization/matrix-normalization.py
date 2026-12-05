import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    matrix = np.asarray(matrix, dtype = float)
    if norm_type == "l1":
        norm = np.linalg.norm(matrix, ord = 1, axis = axis, keepdims = True)
    elif norm_type == "l2":
        if matrix.ndim == 1:
            norm = np.linalg.norm(matrix, ord = 2, axis = axis, keepdims = True)  
        else:
            norm = np.linalg.norm(matrix, ord = None, axis = axis, keepdims = True)
    else:
        norm = np.linalg.norm(matrix, ord = np.inf, axis = axis, keepdims = True)
    print(norm)
    return np.divide(matrix, norm, out = np.zeros_like(matrix), where= norm != 0)
    # return np.divide(matrix, norm[:, np.newaxis], out = np.zeros_like(matrix), where= norm!= 0)
    pass