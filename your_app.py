import streamlit as st

st.set_page_config("Steam Analysis App", page_icon="🌎")

st.title("My Games Dashboard")

st.page_link("your_app.py", label="Home", icon="🏠")
st.page_link("pages/page_1.py", label="Analysis - Top 10", icon="1️⃣")
st.page_link("pages/page_2.py", label="Analysis - Game Gender Map", icon="2️⃣")

