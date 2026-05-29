import pandas as pd

def build_neighbourhood_summary(listings: pd.DataFrame, segments: pd.DataFrame) -> pd.DataFrame:
    required = ["neighbourhood", "price", "minimum_nights", "availability_365", "number_of_reviews", "listing_id"]
    missing = [c for c in required if c not in listings.columns]
    if missing:
        raise ValueError(f"Listings missing required columns: {missing}")
    
    summary = listings.groupby("neighbourhood").agg(
        num_listings=("listing_id", "count"),
        avg_price=("price", "mean"),
        median_price=("price", "median"),
        avg_minimum_nights=("minimum_nights", "mean"),
        availability_365_avg=("availability_365", "mean"),
        total_reviews=("number_of_reviews", "sum"),
    ).reset_index()
    
    summary["reviews_per_listing"] = summary["total_reviews"] / summary["num_listings"]
    
    summary = summary.merge(segments, on="neighbourhood", how="left")
    summary["tourism_segment"] = summary["tourism_segment"].fillna("unknown")
    summary["priority_level"] = summary["priority_level"].fillna("unknown")
    
    cols = [
        "neighbourhood", "num_listings", "avg_price", "median_price",
        "avg_minimum_nights", "availability_365_avg", "total_reviews",
        "reviews_per_listing", "tourism_segment", "priority_level"
    ]
    return summary[cols]