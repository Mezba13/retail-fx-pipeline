import pandas as pd

df = pd.read_excel(r"data\online_retail_II.xlsx", sheet_name=0, nrows=1000, dtype=str)
# print(df.head())
# print(df.dtypes)
# pd.set_option("display.max_columns", None)
# print(df.head())
print(df[df["Customer ID"].isna()])