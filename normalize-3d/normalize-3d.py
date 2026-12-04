import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as v.
    """
    v = np.asarray(v)
    if v.ndim == 1:
        return v / np.linalg.norm(v, ord = 2)
    else:
        T = np.zeros(v.shape)
        for i in range(v.shape[0]):
            ans = np.linalg.norm(v[i], ord = 2)
            if ans == 0:
                T[i] = 0
            else:
                T[i] = v[i]/ans
        return T
    