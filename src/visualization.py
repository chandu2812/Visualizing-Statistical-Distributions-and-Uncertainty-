import matplotlib.pyplot as plt

def plot_histogram(data):

    plt.figure()

    plt.hist(data, bins=30)

    plt.title("Distribution Histogram")

    plt.xlabel("Value")

    plt.ylabel("Frequency")

    plt.show()


def plot_bootstrap_distribution(samples, lower, upper):

    plt.figure()

    plt.hist(samples, bins=30)

    plt.axvline(lower)

    plt.axvline(upper)

    plt.title("Bootstrap Distribution")

    plt.show()