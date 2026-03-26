import streamlit as st

st.title("Priya's Research App")
st.write("Hello! This is my first Streamlit app.")

# A simple interactive button
if st.button('Click for a surprise'):
    st.balloons()
    st.success("It works!")