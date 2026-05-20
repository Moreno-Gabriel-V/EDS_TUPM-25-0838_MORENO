import numpy as np

from scipy.stats import skew


def descriptive_statistics(df):

    print(
        "Mean:",
        np.mean(df["CGPA"])
    )

    print(
        "Median:",
        np.median(df["CGPA"])
    )

    print(
        "Standard Deviation:",
        np.std(df["CGPA"])
    )

    print(
        "Variance:",
        np.var(df["CGPA"])
    )

    print(
        "Skewness:",
        skew(df["CGPA"])
    )