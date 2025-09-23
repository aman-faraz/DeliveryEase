# DeliveryEase — Demand Forecasting & Driver Allocation

This repository contains a Streamlit dashboard that shows hourly demand forecasts per zone and driver allocation recommendations.

## Quickstart (minimal) — run the dashboard locally (recommended for reviewers)

1. Unzip the repo and open a terminal (PowerShell on Windows) in the repo root.
2. Install minimal dependencies and create a virtual environment:

Windows (PowerShell):
```powershell
 Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass #giving admin accesss
.\install_windows.ps1
```

macOS / Linux:
```bash
chmod +x install.sh
./install.sh
```

3. Start the Streamlit dashboard:
```bash
streamlit run app.py
```

The app will try to load `deploy/` CSVs if present; otherwise it will use small demo files in `deploy_sample/` so the dashboard runs out-of-the-box for reviewers.

## Developer notes

- Full training dependencies are not installed by default to keep setup lightweight. If you need full modeling libraries, see `requirements_full.txt` (if present) or install packages individually:
```bash
pip install scikit-learn xgboost lightgbm
```

- Models (if included) live in `deploy/models/`. They are small for demo, but for production consider using Git LFS or cloud storage.
