import numpy as np

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    """
    Returns a NumPy array of shape (seq_len, d_model).
    """
    # Write code here
    M = np.array([[i]*d_model for i in range(seq_len)], dtype=float)
    #return M
    #den = np.arange(0, d_model)
    den = [i if i%2==0 else i-1 for i in range(d_model)]
    den = np.array(den, dtype=float)
    den = den.reshape(1, -1)
    den = base ** (den/d_model)
    #return den.shape
    
    M[:, ::2] = np.sin(M[:, ::2]/den[:, ::2])
    M[:, 1::2] = np.cos(M[:, 1::2]/den[:, 1::2])

    return M