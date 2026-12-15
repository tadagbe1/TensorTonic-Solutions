import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    # Your code here
    # if sequence is empty we return an array of shape (0, 0)
    if not seqs:
        return np.array([], dtype=int).reshape(0, 0)
    # If the max_len is None, max_len is equal the length of the longest sequence in seqs  
    max_len = max_len if max_len else max(len(elt) for elt in seqs)
        
    for i in range(len(seqs)):
        valid_len =  min(len(seqs[i]), max_len) # the number of element we can have from the current list sequence itself
        valid_seq = seqs[i][:valid_len] # the sequence that it correspond to
        remaining = [pad_value] * (max_len - len(seqs[i])) if max_len > len(seqs[i]) else [] # we add the padding to match the max_len
        seqs[i] =  valid_seq + remaining

    return np.array(seqs, dtype=int)
        

















            