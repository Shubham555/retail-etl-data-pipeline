
import pandas as pd

def transform_data(df):
    df = df.drop_duplicates()
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["total_sales"] = df["price"] * df["quantity"]
    return df
