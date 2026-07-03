import os


def export_files(df):

    os.makedirs("output", exist_ok=True)

    df.to_csv(
        "output/analytics_ready.csv",
        index=False
    )

    df.to_csv(
        "output/ml_dataset.csv",
        index=False
    )

    df.to_json(
        "output/customers.json",
        orient="records",
        indent=4
    )

    print("\nDatasets Exported Successfully")