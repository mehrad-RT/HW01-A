import hashlib
import pandas as pd

DIRECT_PII_COLUMNS = ["host_name"]

def pseudonymize_value(value, salt="qbc12"):
    raw = f"{salt}_{value}".encode()
    return hashlib.sha256(raw).hexdigest()[:8]

def handle_pii(df: pd.DataFrame) -> pd.DataFrame:
    for col in DIRECT_PII_COLUMNS:
        if col in df.columns:
            df = df.drop(columns=col)
    
    if "host_id" in df.columns:
        df["host_key"] = df["host_id"].apply(pseudonymize_value)
        df = df.drop(columns="host_id")
    
    return df