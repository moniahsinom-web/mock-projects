from extract import merge_data

local_data, api_data = merge_data()

print(local_data.head())

print(api_data.head())