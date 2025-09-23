# src/dashboard_utils.py
import pandas as pd

def build_zone_summary(alloc: pd.DataFrame):
    zone_summary = (
        alloc.groupby('Zone')
             .agg({
                 'predicted_orders': 'mean',
                 'Available_Drivers': 'first',
                 'Extra_Drivers_Required': 'max'
             })
             .rename(columns={
                 'predicted_orders': 'Avg_Predicted_Demand',
                 'Available_Drivers': 'Drivers_Available',
                 'Extra_Drivers_Required': 'Max_Extra_Required'
             })
             .reset_index()
    )
    return zone_summary
