import pandas as pd


def remove_duplicates(df):

    print("Duplicate Customer IDs Before Removal:",
          df["CustomerID"].duplicated().sum())

    df = df.drop_duplicates(subset=["CustomerID"], keep="first")

    return df


def handle_missing_values(df):

    df.loc[:, "Name"] = df["Name"].fillna("Unknown")
    df.loc["Email"] = df["Email"].fillna("unknown@gmail.com")
    df.loc["Phone"] = df["Phone"].fillna("0000000000")
    df.loc["Address"] = df["Address"].fillna("Unknown Address")
    df.loc["Age"] = df["Age"].fillna(df["Age"].mean())

    return df


def standardize_data(df):

    df["Name"] = df["Name"].str.title()
    df["Email"] = df["Email"].str.lower()
    df["Phone"] = df["Phone"].astype(str).str.replace(" ", "")
    df["Address"] = df["Address"].str.title()
    df["City"] = df["City"].str.title()
    df["State"] = df["State"].str.title()

    return df


def merge_api_data(local_df, api_df):

    api_df["Name"] = (
        api_df["firstName"] +
        " " +
        api_df["lastName"]
    )

    api_df = api_df.rename(columns={
        "id": "CustomerID",
        "age": "Age",
        "email": "Email",
        "phone": "Phone",
        "address.address": "Address",
        "address.city": "City",
        "address.state": "State"
    })

    api_df = api_df.reindex(columns=local_df.columns)

    final_df = pd.concat(
        [local_df, api_df],
        ignore_index=True
    )

    return final_df


def transform_data(local_df, api_df):

    local_df = remove_duplicates(local_df)

    local_df = handle_missing_values(local_df)

    local_df = standardize_data(local_df)

    final_df = merge_api_data(local_df, api_df)

    return final_df