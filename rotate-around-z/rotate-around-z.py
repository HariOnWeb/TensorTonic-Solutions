import numpy as np

def rotate_around_z(points: list, theta: float) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as points.
    """
    # Write code here
    points = np.asarray(points, dtype = float)
    matrix = np.zeros((3, 3), dtype = float)
    matrix[0, 0] = np.cos(theta)
    matrix[0, 1] = -np.sin(theta)
    matrix[1, 0]= np.sin(theta)
    matrix[1,1] = np.cos(theta)
    matrix[2,2] = 1
    return np.matmul(matrix, points.T) if points.ndim == 1 else np.matmul(matrix, points.T).T
    pass