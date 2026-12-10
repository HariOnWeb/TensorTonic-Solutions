import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X)
    mu = np.mean(X, axis = 0)
    # print(mu, mu.shape, X.shape)
    X_c = X - mu[None, :] 
    # print(X_c)
    return np.matmul(np.transpose(X_c), X_c)/(X.shape[0] - 1)
    pass