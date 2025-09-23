#!/usr/bin/env bash
set -euo pipefail
python -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements_min.txt
echo "✅ Installed minimal requirements. Run: streamlit run app.py"
