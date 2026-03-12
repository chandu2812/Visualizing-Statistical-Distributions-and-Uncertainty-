import numpy as np

def distribution_profile(data):

    stats = {
        "mean": np.mean(data),
        "median": np.median(data),
        "std_dev": np.std(data),
        "variance": np.var(data),
        "skewness": ((data - np.mean(data))**3).mean() / np.std(data)**3,
        "kurtosis": ((data - np.mean(data))**4).mean() / np.std(data)**4
    }

    return stats