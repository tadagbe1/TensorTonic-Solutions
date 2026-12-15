import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    if not A:
        return A
    m, n = len(A), len(A[0])
    res = []
    for i in range(n):
        temp = []
        for j in range(m):
            temp.append(A[j][i])
        res.append(temp)
    return np.array(res, dtype=int)
            
            
    
    
