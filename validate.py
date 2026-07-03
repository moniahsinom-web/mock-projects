import pandas as pd


# Validate Customer ID
def validate_customer_id(df):

    missing_ids = df["CustomerID"].isnull().sum()

    print(f"Missing Customer IDs : {missing_ids}")

    if missing_ids > 0:
        print(df[df["CustomerID"].isnull()])


# Validate Email
def validate_email(df):

    invalid_email = df[
        ~df["Email"].fillna("").str.contains("@", regex=False)
    ]

    print(f"Invalid Emails : {len(invalid_email)}")

    if len(invalid_email) > 0:
        print(invalid_email[["CustomerID", "Name", "Email"]])


# Validate Phone Number
def validate_phone(df):

    phone = df["Phone"].fillna("").astype(str)

    invalid_phone = df[
        phone.str.replace(r"\D", "", regex=True).str.len() != 10
    ]

    print(f"Invalid Phone Numbers : {len(invalid_phone)}")

    if len(invalid_phone) > 0:
        print(invalid_phone[["CustomerID", "Name", "Phone"]])


# Validate Duplicate Customer IDs
def validate_duplicates(df):

    duplicate = df[df.duplicated(subset=["CustomerID"], keep=False)]

    print(f"Duplicate Customer IDs : {duplicate['CustomerID'].nunique()}")

    if len(duplicate) > 0:
        print(duplicate[["CustomerID", "Name"]])


# Validate Missing Values
def validate_missing_values(df):

    print("\nMissing Values")

    print(df.isnull().sum())


# Validate Data Types
def validate_datatypes(df):

    print("\nData Types")

    print(df.dtypes)


# Complete Validation
def validate_all(df):

    print("\n========== VALIDATION REPORT ==========\n")

    validate_customer_id(df)

    print()

    validate_email(df)

    print()

    validate_phone(df)

    print()

    validate_duplicates(df)

    print()

    validate_missing_values(df)

    print()

    validate_datatypes(df)

    print("\n========== VALIDATION COMPLETED ==========")