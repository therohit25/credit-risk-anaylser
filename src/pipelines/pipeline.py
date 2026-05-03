from src.data.load_real_data import load_real_data
from src.data.preprocess_real import preprocess_real
from src.features.feature_engineering import add_features
from src.data.database import load_to_db
from src.analytics.kpis import calculate_kpis
from src.analytics.insights import generate_insights
from src.models.train import train_model


def run_pipeline():

    # Load
    df = load_real_data()

    # Preprocess
    df = preprocess_real(df)

    # Features
    df = add_features(df)

    # KPIs
    kpis = calculate_kpis(df)

    # ML
    model, importance, df = train_model(df)

    # 🔥 Add KPIs into dataset
    df["default_rate"] = kpis["default_rate"]
    df["npa_rate"] = kpis["npa_rate"]
    df["high_risk_pct"] = kpis["high_risk_pct"]

    # 🔥 Region aggregation
    region_risk = df.groupby("region")["dpd"].mean().reset_index()
    region_risk.rename(columns={"dpd": "region_avg_dpd"}, inplace=True)
    df = df.merge(region_risk, on="region", how="left")

    # 🔥 Employment aggregation
    emp_risk = df.groupby("employment_type")["dpd"].mean().reset_index()
    emp_risk.rename(columns={"dpd": "emp_avg_dpd"}, inplace=True)
    df = df.merge(emp_risk, on="employment_type", how="left")

    # Store DB
    load_to_db(df)

    # Export
    df.to_csv("data/processed/loans_final.csv", index=False)

    # Insights
    insights = generate_insights(df, importance)

    return df, kpis, insights, importance