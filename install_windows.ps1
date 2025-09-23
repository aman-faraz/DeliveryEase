# Minimal installer for DeliveryEase (Windows PowerShell)
$ErrorActionPreference = "Stop"
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements_min.txt
Write-Host "✅ Installed minimal requirements. Run: streamlit run app.py"
