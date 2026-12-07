import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    # pass
    x = np.asarray(x, float)
    # mean = float(np.mean(x))
    var = p*(1-p)
    # pmfs = [p if _ == 1 else 1-p for _ in x]
    probs = np.where(x==1, p, 1-p)
    return {
        "pmf": probs,
        "mean": float(p),
        "variance": float(var)
    }