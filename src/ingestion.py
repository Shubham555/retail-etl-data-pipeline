
import pandas as pd

def ingest_data():
    df = pd.read_csv("data/raw_sales.csv")
    print("Data Ingested Successfully")
    return df
