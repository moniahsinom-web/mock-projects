import pandas as pd


def summary_statistics(df):

    print("\n========== SUMMARY STATISTICS ==========")

    print(df.describe(include="all"))

    return df.describe(include="all")


def customer_behavior(df):

    print("\n========== CUSTOMER BEHAVIOR ==========")

    print("Total Customers :", len(df))

    print("Average Spending :", round(df["TotalSpent"].mean(), 2))

    print("Maximum Spending :", df["TotalSpent"].max())

    print("Minimum Spending :", df["TotalSpent"].min())

    print("Average Orders :", round(df["Orders"].mean(), 2))


def customer_segments(df):

    print("\n========== CUSTOMER SEGMENTS ==========")

    print(df["CustomerSegment"].value_counts())


def top_customers(df):

    print("\n========== TOP 10 CUSTOMERS ==========")

    top = df.sort_values(
        by="TotalSpent",
        ascending=False
    ).head(10)

    print(top[["CustomerID", "Name", "TotalSpent"]])

    return top


def data_quality_report(df):

    report = pd.DataFrame({
        "Missing Values": df.isnull().sum(),
        "Data Type": df.dtypes
    })

    report.to_csv(
        "output/data_quality_report.csv"
    )

    print("\nData Quality Report Saved")


def business_insights(df):

    print("\n========== BUSINESS INSIGHTS ==========")

    highest = df.loc[df["TotalSpent"].idxmax()]

    print("Highest Spending Customer :", highest["Name"])

    print("Highest Spending :", highest["TotalSpent"])

    print("Most Common Segment :")

    print(df["CustomerSegment"].mode()[0])


def analysis(df):

    summary_statistics(df)

    customer_behavior(df)

    customer_segments(df)

    top_customers(df)

    data_quality_report(df)

    business_insights(df)