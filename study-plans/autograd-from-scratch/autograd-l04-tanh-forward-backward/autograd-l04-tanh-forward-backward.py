import torch

def tanh_forward_backward(x: torch.Tensor, upstream_gradient: torch.Tensor) -> tuple:
    """
    Returns a tuple of scalar tensors: tanh output and input gradient.
    """
    res = torch.tanh(x)
    return (res, upstream_gradient * (1 - res ** 2))
    pass
