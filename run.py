from src.pipelines.pipeline import run_pipeline

df, kpis, insights, importance = run_pipeline()

print("\nKPIs:", kpis)
print("\nInsights:")
for i in insights:
    print("-", i)