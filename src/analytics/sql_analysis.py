from src.data.database import run_query

# Default rate using SQL
def sql_default_rate():
    query = """
    SELECT 
        COUNT(CASE WHEN loan_status = 'default' THEN 1 END) * 100.0 / COUNT(*) AS default_rate
    FROM loans
    """
    return run_query(query)


# Region risk
def sql_region_risk():
    query = """
    SELECT region, AVG(dpd) AS avg_dpd
    FROM loans
    GROUP BY region
    ORDER BY avg_dpd DESC
    """
    return run_query(query)


# Employment risk
def sql_employment_risk():
    query = """
    SELECT employment_type, AVG(dpd) AS avg_dpd
    FROM loans
    GROUP BY employment_type
    ORDER BY avg_dpd DESC
    """
    return run_query(query)


# High-risk percentage
def sql_high_risk():
    query = """
    SELECT 
        COUNT(CASE WHEN dpd > 60 THEN 1 END) * 100.0 / COUNT(*) AS high_risk_pct
    FROM loans
    """
    return run_query(query)


def sql_top_risk_segment():
    query = """
    SELECT employment_type, AVG(dpd) as avg_dpd
    FROM loans
    GROUP BY employment_type
    ORDER BY avg_dpd DESC
    LIMIT 1
    """
    return run_query(query)