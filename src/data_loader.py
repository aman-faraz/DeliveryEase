# src/data_loader.py
import pandas as pd
from pathlib import Path

def load_deploy_csv(name: str):
    """
    Load CSV from deploy/ if present, otherwise fall back to deploy_sample/.
    name: 'future_preds.csv' | 'alloc.csv' | 'driver_supply.csv'
    """
    for base in [Path("deploy"), Path("deploy_sample")]: 
        p = base / name
        if p.exists():
            # try to parse timestamp column if present
            try:
                df = pd.read_csv(p, parse_dates=[c for c in pd.read_csv(p, nrows=0).columns if 'timestamp' in c.lower()])
            except Exception:
                df = pd.read_csv(p)
            return df
    raise FileNotFoundError(f"{name} not found in deploy/ or deploy_sample/")

def load_all():
    fps = load_deploy_csv("future_preds.csv")
    alloc = load_deploy_csv("alloc.csv")
    driver_supply = load_deploy_csv("driver_supply.csv")
    return fps, alloc, driver_supply
