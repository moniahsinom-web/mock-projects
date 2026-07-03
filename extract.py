import pandas as pd
import requests
from config import CSV_FILE, EXCEL_FILE, JSON_FILE, API_URL


def read_csv():
    df = pd.read_csv(CSV_FILE)
    print("CSV Loaded Successfully")
    return df


def read_excel():
    df = pd.read_excel(EXCEL_FILE)
    print("Excel Loaded Successfully")
    return df


def read_json():
    df = pd.read_json(JSON_FILE)
    print("JSON Loaded Successfully")
    return df


def read_api():

    response = requests.get(API_URL)

    data = response.json()

    df = pd.json_normalize(data["users"])

    print("API Loaded Successfully")

    return df


def merge_data():

    csv_df = read_csv()

    excel_df = read_excel()

    json_df = read_json()

    api_df = read_api()

    merged = pd.concat(
        [csv_df, excel_df, json_df],
        ignore_index=True
    )

    print("Local datasets merged")

    return merged, api_df