import pandas as pd

def validate_summary(df: pd.DataFrame) -> None:
    if df.empty:
        raise ValueError("Summary dataframe is empty.")
    
    required = {
        "neighbourhood", "num_listings", "avg_price", "median_price",
        "avg_minimum_nights", "availability_365_avg", "total_reviews",
        "reviews_per_listing", "tourism_segment", "priority_level"
    }
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns in summary: {missing}")
    
    pii_cols = {"host_name", "host_id", "reviewer_name", "reviewer_id", "listing_url", "host_url"}
    found = pii_cols.intersection(df.columns)
    if found:
        raise ValueError(f"PII columns found: {found}")
    
    if df["neighbourhood"].isnull().any():
        raise ValueError("neighbourhood contains null values.")
    if (df["num_listings"] <= 0).any():
        raise ValueError("num_listings must be > 0.")
    if (df["avg_price"] < 0).any():
        raise ValueError("avg_price must be >= 0.")
    if ((df["availability_365_avg"] < 0) | (df["availability_365_avg"] > 365)).any():
        raise ValueError("availability_365_avg must be between 0 and 365.")