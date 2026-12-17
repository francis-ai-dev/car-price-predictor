import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="IT Online Streamlit App", layout="centered")
st.title("Hello IT online Apps")
st.caption("Streamlit App Dashboard")
st.write("Hi This page is generated to showcase how Streamlit works")

st.subheader("Data captured from London Dataset")

df=pd.DataFrame({
    "city":["Paris", "London", "Berlin", "Sweden"],
    "temp":[21, 22, 16, 24],
    "rain":[False, False, True, False]
    })
st.dataframe(df, use_container_width=True)

st.subheader("Line Chart for the data")

chart_df=pd.DataFrame(np.random.randn(20,3), columns=list("ABC"))
st.dataframe(chart_df)
st.line_chart(chart_df)
