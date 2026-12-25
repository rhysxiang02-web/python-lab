#!/bin/zsh
cd "${0:A:h}" || exit 1
py=.venv312/bin/python
[[ -x "$py" ]] || py=.venv/bin/python
exec "$py" -m streamlit run app_ai_extended.py --server.address 127.0.0.1 --browser.serverAddress localhost --browser.gatherUsageStats false
