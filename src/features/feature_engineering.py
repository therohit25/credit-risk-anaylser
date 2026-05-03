def add_features(df):

    df["lti"] = df["loan_amount"] / df["income"]
    df["emi_ratio"] = df["emi"] / df["income"]

    # DPD buckets
    def bucket(x):
        if x == 0:
            return "0"
        elif x <= 30:
            return "1-30"
        elif x <= 60:
            return "31-60"
        else:
            return "60+"

    df["dpd_bucket"] = df["dpd"].apply(bucket)

    return df