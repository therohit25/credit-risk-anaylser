def generate_insights(df, importance):

    insights = []

    # 1. LTI impact
    high_lti = df[df["lti"] > df["lti"].quantile(0.8)]
    low_lti = df[df["lti"] <= df["lti"].quantile(0.8)]

    high_lti_dpd = high_lti["dpd"].mean()
    low_lti_dpd = low_lti["dpd"].mean()

    insights.append(
        f"Top 20% LTI customers have {high_lti_dpd:.2f} avg DPD vs {low_lti_dpd:.2f}"
    )

    # 2. Employment risk
    emp = df.groupby("employment_type")["dpd"].mean()

    if len(emp) > 1:
        diff = emp.max() - emp.min()
        insights.append(
            f"Risk varies by employment type with ~{diff:.2f} DPD difference"
        )

    # 3. Region risk
    region = df.groupby("region")["dpd"].mean()
    insights.append(
        f"Highest risk region has avg DPD {region.max():.2f}"
    )

    # 4. Feature importance
    top_feature = importance.iloc[0]["feature"]
    insights.append(f"Top risk driver identified: {top_feature}")

    return insights