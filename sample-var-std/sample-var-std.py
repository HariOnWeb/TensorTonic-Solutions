import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x = np.asarray(x)
    n = x.shape[0]
    mean = np.mean(x) 
    ans = (np.sum((x - mean) ** 2))/(n - 1)
    return {"variance": ans, "standard_deviation" : np.sqrt(ans)}
    pass