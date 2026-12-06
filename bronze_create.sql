CREATE SCHEMA if not exists bronze;
CREATE SCHEMA if not exists silver;
CREATE SCHEMA if not exists gold;


CREATE TABLE if not exists bronze.online_retail_raw (
    invoice TEXT,
    stock_code TEXT,
    description TEXT,
    quantity TEXT,
    invoice_date TEXT,
    price TEXT,
    customer_id TEXT,
    country TEXT,
    sheet_name TEXT NOT NULL,
    source_row INTEGER NOT NULL,
    PRIMARY KEY (sheet_name, source_row)
);
