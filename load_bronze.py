import os
import pandas as pd
import psycopg
from dotenv import load_dotenv
import time
from pathlib import Path
Base_Dir = Path(__file__).resolve().parent
start = time.time()
load_dotenv(Base_Dir / ".env")

def load_sheet_to_bronze(cur,file_path,sheet_name,nrows):
    df=pd.read_excel(file_path, sheet_name=sheet_name, nrows=nrows, dtype=str)
   

    df=df.rename(
    columns={
        "Invoice": "invoice",
        "StockCode": "stock_code",
        "Description": "description",
        "Quantity": "quantity",
        "InvoiceDate": "invoice_date",
        "Price": "price",
        "Customer ID": "customer_id",
        "Country": "country"
    }
    )

    df["sheet_name"]=sheet_name
    df["source_row"]=df.index + 2

    missing_before=df.isna().sum()

    df = df.astype(object).where(df.notna(), None)

    missing_after=df.isna().sum()

# print("Missing values before conversion:")
# print(missing_before)
# print("Missing values after conversion:")
# print(missing_after)

    columns = [
        "invoice",
        "stock_code",
        "description",
        "quantity",
        "invoice_date",
        "price",
        "customer_id",
        "country",
        "sheet_name",
        "source_row"
    ]

    df = df[columns]
    with cur.copy("""copy bronze.online_retail_raw (
            invoice, 
            stock_code, 
            description, 
            quantity, 
            invoice_date, 
            price, 
            customer_id, 
            country, 
            sheet_name, 
            source_row) from stdin""") as copy:
                for row in df.itertuples(index=False):
                    copy.write_row(row)
    end = time.time()
    
    print(f"Execution time: {end - start:.2f} seconds")
    print("Bronze loading completed successfully.")
    return len(df)
    
FILE_PATH = os.getenv("FILE_PATH")

excel= pd.ExcelFile(FILE_PATH)
# print(excel.sheet_names)
sheet_names=excel.sheet_names

with psycopg.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
) as conn:
    with conn.cursor() as cur:
        cur.execute("truncate table bronze.online_retail_raw")
        total=0
        for sheet in sheet_names:
              loaded_rows=load_sheet_to_bronze(cur, FILE_PATH, sheet_name=sheet, nrows=None)
              print(f"Loaded {loaded_rows} rows from sheet: {sheet}")
              total += loaded_rows
        
        print("Total rows loaded:", total)