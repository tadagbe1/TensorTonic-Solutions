import numpy as np

def dropout(
    x: list,
    p: float = 0.5,
    rng: np.random.Generator = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Returns (output, dropout_pattern) as NumPy arrays matching the shape of x.
    """
    # Write code here
    x = np.array(x)
    dropout_pattern = np.zeros(x.shape, dtype=float)
    
    mask = np.random.random(x.shape, generator=rng) if not rng else rng.random(x.shape)
    #mask = mask / mask.sum(axis=1)
    dropout_pattern[mask < 1-p] = (1/(1-p))
    x = x * dropout_pattern
    
    return x, dropout_pattern