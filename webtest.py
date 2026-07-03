import streamlit as st

st.title("はじめてのWebアプリ")

name = st.text_input("名前")

if name:
    st.write(f"こんにちは {name} さん！")
    