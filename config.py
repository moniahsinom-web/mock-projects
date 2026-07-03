import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FOLDER = os.path.join(BASE_DIR, "data")

CSV_FILE = os.path.join(DATA_FOLDER, "customers.csv")

EXCEL_FILE = os.path.join(DATA_FOLDER, "customers.xlsx")

JSON_FILE = os.path.join(DATA_FOLDER, "customers.json")

API_URL = "https://dummyjson.com/users"