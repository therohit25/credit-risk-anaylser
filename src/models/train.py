from sklearn.ensemble import RandomForestClassifier
import pandas as pd

def train_model(df):

    sample_size = min(10000, len(df))
    df_sample = df.sample(n=sample_size, random_state=42)

    X = df_sample[["income", "loan_amount", "lti", "emi_ratio", "dti"]]
    y = (df_sample["loan_status"] == "default").astype(int)

    model = RandomForestClassifier(
        n_estimators=50,
        max_depth=5,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X, y)

    # Apply model to full data
    X_full = df[["income", "loan_amount", "lti", "emi_ratio", "dti"]]

    df["risk_score"] = model.predict_proba(X_full)[:, 1]
    df["predicted_default"] = (df["risk_score"] > 0.5).astype(int)

    importance = pd.DataFrame({
        "feature": X.columns,
        "importance": model.feature_importances_
    }).sort_values(by="importance", ascending=False)

    return model, importance, df