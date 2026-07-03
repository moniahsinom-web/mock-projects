from extract import merge_data
from validate import validate_all
from transform import transform_data
from feature_engineering import feature_engineering
from analysis import analysis
from database import save_to_database
from export import export_files


def main():

    local_data, api_data = merge_data()

    validate_all(local_data)

    final_df = transform_data(local_data, api_data)

    final_df = feature_engineering(final_df)

    analysis(final_df)

    save_to_database(final_df)

    export_files(final_df)

    final_df.to_csv(
        "output/cleaned_customers.csv",
        index=False
    )

    print("\nETL Pipeline Completed Successfully")


if __name__ == "__main__":
    main()