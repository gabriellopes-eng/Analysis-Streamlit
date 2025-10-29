import streamlit as st

st.set_page_config(page_title="Steam Analysis App", page_icon="🌎", layout="wide")

st.title("🎮 My Games Dashboard")
st.caption("Explore análises de horas jogadas e gêneros")

st.divider()

st.subheader("📂 Navegação")

st.page_link("your_app.py", label="Home", icon="🏠")
st.page_link("pages/page_1.py", label="Analysis – Top 10", icon="🔟")
st.page_link("pages/page_2.py", label="Analysis – Game Genre Map", icon="🗺️")
