import numpy as np

def bootstrap_sampling(data, iterations=1000):

    results = []

    for _ in range(iterations):

        sample = np.random.choice(data, size=len(data), replace=True)

        results.append(np.mean(sample))

    return np.array(results)


def confidence_interval(samples, confidence=95):

    lower = np.percentile(samples, (100-confidence)/2)

    upper = np.percentile(samples, 100-(100-confidence)/2)

    return lower, upper