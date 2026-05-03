import pandas as pd

def load_real_data(path="data/raw/lending_club.csv"):
    df = pd.read_csv(path, low_memory=False)

    # Keep only required columns (based on your dataset)
    df = df[[
        "loan_amount",
        "annual_income",
        "loan_status",
        "emp_length",
        "state",
        "debt_to_income",
        "term",
        "installment"
    ]]

    return df