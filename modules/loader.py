import pandas as pd


def load_dataset():

    df = pd.read_csv(
        "datasets/final_bias_hiring_dataset.csv"
    )

    print("Dataset Loaded")

    return df