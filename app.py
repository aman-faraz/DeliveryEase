# app.py - DeliveryEase dashboard (minimal, fallback demo ready)
import streamlit as st
from pathlib import Path
from src.data_loader import load_all
from src.dashboard_utils import build_zone_summary
import matplotlib.pyplot as plt
import pandas as pd

st.set_page_config(layout="wide", page_title="DeliveryEase — Dashboard")
st.title("DeliveryEase — Demand Forecasting & Driver Allocation")


try:
    fp, alloc, driver_supply = load_all()
    st.success("Loaded data from deploy/ or deploy_sample/")
except Exception as e:
    st.error(f"Unable to load data: {e}")
    st.stop()

zone_summary = build_zone_summary(alloc)
st.subheader("Zone summary (sorted by max extra drivers required)")
st.dataframe(zone_summary.sort_values("Max_Extra_Required", ascending=False))

st.subheader("Heatmap — predicted orders (last 24h) for top zones")
most_recent = fp['timestamp'].max()
hour_cutoff = most_recent - pd.Timedelta(hours=24)
heat_df = fp[fp['timestamp'] >= hour_cutoff].copy()
heat_df['hour'] = heat_df['timestamp'].dt.floor('H')
pivot = heat_df.pivot_table(index='Zone', columns='hour', values='predicted_orders', aggfunc='sum', fill_value=0)
top_zones = pivot.mean(axis=1).sort_values(ascending=False).head(20).index
plot_pivot = pivot.loc[top_zones]

fig, ax = plt.subplots(figsize=(12,6))
im = ax.imshow(plot_pivot.values, aspect='auto', interpolation='nearest')
ax.set_yticks(range(len(plot_pivot.index)))
ax.set_yticklabels(plot_pivot.index)
ax.set_xticks(range(len(plot_pivot.columns)))
ax.set_xticklabels([c.strftime('%H:%M\n%d-%b') for c in plot_pivot.columns], rotation=45, ha='right')
fig.colorbar(im, ax=ax, label='Predicted orders (sum per hour)')
st.pyplot(fig)

st.markdown("**Notes:** The app uses `deploy/` if present. For reviewers, `deploy_sample/` contains small CSVs so the dashboard runs immediately.")
