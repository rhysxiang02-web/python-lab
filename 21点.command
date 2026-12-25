#!/bin/zsh
cd "${0:A:h}" || exit 1
py=.venv312/bin/python
[[ -x "$py" ]] || py=.venv/bin/python
exec "$py" game.py
