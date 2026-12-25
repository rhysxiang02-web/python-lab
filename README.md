# Python Lab · Linshu / Offer Forge M3.02
Codex 辅助示范，供独立复练。所有汇率均为教材示例，不是市场报价。两版程序都由 AI 编写，不能当作已完成的手写作业。

## 在这台 Mac 上
原项目目录内双击“货币换算.command”或“21点.command”。换算器用浏览器打开，停止时按 Control+C。21 点用 h 要牌、s 停牌，y 再来。关闭后累计分数重置。
启动器优先使用 .venv312（Python 3.12.16、Streamlit 1.69.0、uv 0.14.0）。备用 .venv 通过 --system-site-packages 复用 Anaconda Python 3.14 和 Streamlit 1.58.0，未修改 base。用 .venv312/bin/python -m unittest -v 复测。AppTest 已通过。2026-12-25 在本地浏览器实测扩展版，100 USD 换得 92 EUR，互换币种后输入 92 EUR 得到 100 USD。
## 换电脑或从压缩包开始
在全新目录解压，先检查 mise.toml，在有网络和 mise 的环境中依次执行：
```sh
mise trust
mise install
mise run venv-create
mise run inst
uv run python -m unittest -v
uv run streamlit run app.py
# 结束上一个服务后
uv run streamlit run app_ai_extended.py
uv run python game.py
```
课程环境已通过 6 组测试及 uv lock --check。uv sync 解析依赖后生成 uv.lock，提交它可保留同一套版本。不要把 .venv 放进 Git。
## 从问题到程序
- 例子：球场售票网站要报告上座率。先按场次确定开放座位数，排除退款和无效票，再按票号去重统计实际入场人数，最后除以开放座位数。若场地未开放，显示“无数据”。扫码事件直接计数会重复计算二次进场的人。
- 课程外练习：计算退款订单占比。先筛已付款订单，再用订单编号匹配成功退款，去重后计数。四笔订单中两笔有退款，就是 50%，其中一笔分两次退也只计一次。可以用 Python 的集合验证去重。
- hello.py → greet.py → tmp/syntax.py：改一行，运行，看输出。故意拼错 favorite_number 触发 NameError，修复后 7+10 输出 17。
- stats.py 负责统计，main.py 负责调用。tmp/repeat.py 导入两次 probe，顶层输出仅一次。同一进程会缓存已导入模块。
- app.py 是基础示范，app_ai_extended.py 复用渲染函数并启用交换按钮。每次交互会重跑脚本，交换回调先更新 session_state，页面才会显示新选择。100 USD → 92 EUR，92 EUR → 100 USD，0 → 0。
- cards.py 管理牌与点数，game.py 处理回合。A 先算 11，超过 21 时每次减 10，直到不爆或没有可降级的 A。电脑低于 17 继续抽。扩展功能是连续对局与计分。
## 本人复练
在另一个空目录先自己写一版换算器，再对照示范，记录实际用时和遇到的困难。自己玩到胜负、爆牌、无效输入和平局。在新 AI 对话中检查 tmp/ 约定，评估一个陌生依赖，并完成课程口述、自测和收尾。38 道题按课程要求自测，未记录成绩。
