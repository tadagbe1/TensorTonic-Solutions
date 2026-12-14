import numpy as np

def _sigmoid(z: np.ndarray) -> np.ndarray:
    """
    Returns elementwise sigmoid values.
    """
    return np.where(z >= 0, 1/(1+np.exp(-z)), np.exp(z)/(1+np.exp(z)))

def train_logistic_regression(X: np.ndarray, y: np.ndarray, lr: float = 0.1, steps: int = 1000) -> tuple[np.ndarray, float]:
    """
    Returns the trained weights and bias as (w, b).
    """
    # Write code here
    eps = 10e-12
    # X (m, n)
    y = y.reshape(y.shape[0], 1)
    # y (m, 1)
    w = np.zeros((X.shape[1], 1), dtype=float) # (n, 1)
    b = 0 # (1, )
    for i in range(steps):
        # forward pass
        p = _sigmoid(X @ w + b) # (m, 1)
        # loss calculation
        loss = (y * np.log(p+eps) + (1-y)*np.log(1-p+eps))
        loss = - loss.mean(axis=0)
        # gradient calculation
        dw = - (X.T @ (y - p)) / X.shape[0] # (n, 1)
        db = - np.mean(y - p) # (1, )
        # parameters update
        w -= lr*dw
        b -= lr*db
        
    return w.reshape(-1), b
    
    
    