
from ingestion import ingest_data
from transformation import transform_data
from load_db import load_to_db

def run_pipeline():
    df = ingest_data()
    df = transform_data(df)
    load_to_db(df)

if __name__ == "__main__":
    run_pipeline()
