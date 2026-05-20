def clean_dataset(df):

    df = df.drop_duplicates()

    df = df.ffill()

    print("Dataset Cleaned")

    return df


def apply_filter(df):

    filtered_df = df[
        (df["CGPA"] >= 3.4)
        &
        (df["CGPA"] <= 3.8)
    ]

    print("Unique Filter Applied")

    return filtered_df


def save_dataset(df):

    df.to_csv(
        "datasets/dataset_cleaned.csv",
        index=False
    )

    print("Cleaned Dataset Saved")