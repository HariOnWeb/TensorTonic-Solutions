def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    def function(a,b,c):
        return (a * b) + c
    def estimate(x,y,z):
        return (function(x, y, z) - function(a, b, c))/h
    return (function(a,b,c), estimate(a + h, b, c), estimate(a, b + h, c), estimate(a,b,c+h))
    pass
