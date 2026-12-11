import streamlit as st

st.title("Third page")
st.write("Visits:", st.session_state.get("visits", 0))
