import pandas as pd

from src.preprocessing import load_data, clean_data
from src.profiling import distribution_profile
from src.bootstrap import bootstrap_sampling, confidence_interval
from src.visualization import plot_histogram, plot_bootstrap_distribution
from src.interactive import interactive_histogram


DATA_PATH = "data/dataset.csv"

NUMERIC_COLUMNS = [
    "salary",
    "product_price",
    "sales_revenue",
    "quantity_sold",
    "experience_years"
]


def analyze_column(df, column):

    print("\n==============================")
    print(f"Analyzing Column: {column}")
    print("==============================")

    data = df[column].values

    # distribution stats
    stats = distribution_profile(data)

    print("\nDistribution Statistics")
    for k, v in stats.items():
        print(f"{k}: {v}")

    # histogram
    plot_histogram(data)

    # bootstrap
    boot_samples = bootstrap_sampling(data, iterations=1000)

    lower, upper = confidence_interval(boot_samples)

    print("\nConfidence Interval (95%)")
    print(lower, upper)

    plot_bootstrap_distribution(boot_samples, lower, upper)

    # interactive
    interactive_histogram(data)


def main():

    df = load_data(DATA_PATH)

    df = clean_data(df)

    print("\nDataset Shape:", df.shape)

    for col in NUMERIC_COLUMNS:
        analyze_column(df, col)


if __name__ == "__main__":
    main()