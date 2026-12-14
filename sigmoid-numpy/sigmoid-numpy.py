import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Write code here
    x = np.asarray(x, dtype=float)
    # return 1/(1 + np.exp(-x)) not good for numerical stability
    # Here is the more stable version
    x = np.where(x>=0, 1 / (1 + np.exp(-x)), np.exp(x) / (1 + np.exp(x)))
    return x