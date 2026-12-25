#!/bin/zsh
cd "${0:A:h}" || exit 1
exec .venv/bin/python -m streamlit run app_ai_extended.py --server.address 127.0.0.1 --browser.gatherUsageStats false
