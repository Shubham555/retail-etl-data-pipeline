
from sqlalchemy import create_engine

def load_to_db(df):
    engine = create_engine("sqlite:///retail.db")
    df.to_sql("sales_data", engine, if_exists="replace", index=False)
    print("Data loaded into database")
