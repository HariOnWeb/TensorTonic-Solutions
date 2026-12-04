import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    # Write code here
    v = np.asarray(v)
    if len(v.shape) == 1:
        return np.linalg.norm(v, ord = 2)
    else:
        r, c = v.shape
        ans = np.zeros(r)
        for i in range(r):
            ans[i] = np.linalg.norm(v[i], ord = 2)
        return ans
    pass