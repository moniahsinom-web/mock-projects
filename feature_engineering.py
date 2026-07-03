import pandas as pd
import numpy as np


# Create Age Group
def create_age_group(df):

    df["AgeGroup"] = pd.cut(
        df["Age"],
        bins=[0,18,30,45,60,100],
        labels=[
            "Child",
            "Young Adult",
            "Adult",
            "Middle Age",
            "Senior"
        ]
    )

    return df


# Purchase Frequency
def purchase_frequency(df):

    df["PurchaseFrequency"] = (
        df["Orders"] / 12
    ).round(2)

    return df


# Average Order Value
def average_order_value(df):

    df["AverageOrderValue"] = (
        df["TotalSpent"] /
        df["Orders"]
    ).round(2)

    return df


# Customer Lifetime Value
def customer_lifetime_value(df):

    customer_lifespan = 5

    df["CLV"] = (
        df["AverageOrderValue"] *
        df["PurchaseFrequency"] *
        customer_lifespan
    ).round(2)

    return df


# Customer Segment using NumPy
def customer_segment(df):

    conditions = [
        df["TotalSpent"] >= 15000,
        df["TotalSpent"] >= 8000,
        df["TotalSpent"] >= 3000
    ]

    choices = [
        "Premium",
        "Gold",
        "Silver"
    ]

    df["CustomerSegment"] = np.select(
        conditions,
        choices,
        default="Bronze"
    )

    return df


# Complete Feature Engineering
def feature_engineering(df):

    df = create_age_group(df)

    df = purchase_frequency(df)

    df = average_order_value(df)

    df = customer_lifetime_value(df)

    df = customer_segment(df)

    return df