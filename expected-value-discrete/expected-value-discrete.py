import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    # pass

    return float(np.sum(np.asarray(x,float)*np.asarray(p, float)))