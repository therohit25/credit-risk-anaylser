import sqlite3
import pandas as pd

DB_PATH = "data/loans.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def load_to_db(df):
    conn = get_connection()
    df.to_sql("loans", conn, if_exists="replace", index=False)
    conn.close()

def run_query(query):
    conn = get_connection()
    result = pd.read_sql(query, conn)
    conn.close()
    return result