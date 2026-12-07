import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    A = np.asarray(a, dtype=np.float64)
    B = np.asarray(b, dtype=np.float64)
    magnitude_a = np.linalg.norm(A)
    magnitude_b = np.linalg.norm(B)
    if magnitude_a ==0 or magnitude_b ==0: return 0
    return A@B/(magnitude_a*magnitude_b)