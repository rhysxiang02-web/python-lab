#!/bin/zsh
set -eu
cd "${0:A:h}"
export PATH="/opt/homebrew/bin:$PATH"
# Only trust the exact reviewed project configuration.
[[ "$(shasum -a 256 mise.toml | cut -d' ' -f1)" == "acf9b07220f21b6f4a0ac980a3df40b64e591ee0b1c9db6a0ef290ccbc275e29" ]] || { echo 'mise.toml 已变化，请先复核。'; exit 1; }
unset VIRTUAL_ENV PYTHONHOME PYTHONPATH
mise trust "$PWD/mise.toml"
mise install python@3.12 uv@latest
export UV_PROJECT_ENVIRONMENT="$PWD/.venv312"
export UV_PYTHON="$(mise which python)"
"$UV_PYTHON" -c 'import sys; assert sys.version_info[:2] == (3,12); print(sys.version)'
if [[ ! -e .venv312 ]]; then
  mise exec -- uv venv --python "$UV_PYTHON" .venv312
fi
mise run inst
.venv312/bin/python -c 'import sys,streamlit; assert sys.version_info[:2] == (3,12); print(sys.executable,streamlit.__version__)'
.venv312/bin/python -m unittest -v
echo '在浏览器中检查换算结果；按 Control+C 停止。'
exec .venv312/bin/python -m streamlit run app_ai_extended.py --server.address 127.0.0.1 --browser.serverAddress localhost --browser.gatherUsageStats false
