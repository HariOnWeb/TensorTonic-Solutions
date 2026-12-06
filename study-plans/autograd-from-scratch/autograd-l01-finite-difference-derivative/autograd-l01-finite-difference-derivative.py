import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """
    coeff = np.asarray(coefficients, dtype = float)
    fx = np.fromiter((np.pow(x, i) for i in range(len(coeff))), dtype = float)
    fx_h = np.fromiter((np.pow(x + h, i) for i in range(len(coeff))), dtype = float)
    return (np.dot(coeff, fx), np.dot(coeff, fx_h), (np.dot(coeff, fx_h) - np.dot(coeff, fx))/h)
    pass
