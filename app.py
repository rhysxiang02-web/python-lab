"""Reference exercise, created with AI. Rebuild separately for practice."""

import streamlit as st

RATES = {"USD": 1.0, "EUR": 0.92, "CNY": 7.24, "GBP": 0.79, "JPY": 149.50}


def convert(amount, source, target):
    return amount / RATES[source] * RATES[target]


def swap():
    st.session_state.source, st.session_state.target = (
        st.session_state.target,
        st.session_state.source,
    )


def render(extended=False):
    st.set_page_config(page_title="Currency Lab", page_icon="💱")
    st.title("货币换算")
    st.caption("课程练习 · 固定示例汇率，不用于实际交易")
    amount = st.number_input("金额", min_value=0.0, value=100.0, step=10.0)
    a, b = st.columns(2)
    source = a.selectbox("From", list(RATES), key="source")
    target = b.selectbox("To", list(RATES), index=1, key="target")
    if extended:
        st.button("⇄ 互换币种", on_click=swap)
    with st.container(border=True):
        st.metric("换算结果", f"{convert(amount, source, target):,.2f} {target}")
        st.write(f"1 {source} = {convert(1, source, target):.5f} {target}")


if __name__ == "__main__":
    render()
