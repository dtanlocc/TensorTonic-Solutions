from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    mean =  float(sum(x)/len(x))
    # n = len(x)
    # if n%2 != 0:
    #     median = float(x[n//2])
    # else:
    #     x1 = x[len(x)//2]
    #     x2 = x[(len(x)//2)-1]
    #     median = float((x1+x2)/2)
    counts = Counter(x)
    max_count = max(counts.values())
    modes = [key for key,val in counts.items() if val==max_count]
    return {
        "mean": mean,
        "median": np.median(np.asarray(x,float)),
        "mode": float(modes[0]) if len(modes)==1 else float(min(modes))
    }
    