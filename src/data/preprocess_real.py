import numpy as np
import pandas as pd

def preprocess_real(df):

    # Rename columns
    df = df.rename(columns={
        "loan_amount": "loan_amount",
        "annual_income": "income",
        "state": "region",
        "emp_length": "employment_type",
        "debt_to_income": "dti"
    })

    # Filter valid loan statuses
    df = df[df["loan_status"].isin(["Fully Paid", "Charged Off"])]

    # Convert to binary
    df["loan_status"] = df["loan_status"].apply(
        lambda x: "default" if x == "Charged Off" else "paid"
    )

    # Drop missing values
    df = df.dropna()

    # Tenure
    if pd.api.types.is_string_dtype(df["term"]):
        df["tenure_months"] = df["term"].str.extract(r'(\d+)').astype(int)
    else:
        df["tenure_months"] = df["term"]

    # EMI
    df["emi"] = df["installment"]

    # Simulated DPD
    df["dpd"] = (
        (df["loan_amount"] / df["income"]) * 50 +
        np.random.normal(0, 10, len(df))
    ).astype(int)

    df["dpd"] = df["dpd"].clip(0)

    return df