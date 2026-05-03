def calculate_kpis(df):

    total_loans = len(df)
    default_rate = (df["loan_status"] == "default").mean()
    npa_rate = (df["dpd"] > 90).mean()
    high_risk_pct = (df["dpd"] > 60).mean()

    return {
        "total_loans": total_loans,
        "default_rate": default_rate,
        "npa_rate": npa_rate,
        "high_risk_pct": high_risk_pct
    }