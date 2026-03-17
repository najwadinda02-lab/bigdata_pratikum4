import streamlit as st
import pandas as pd
import json
import os

st.set_page_config(page_title="E-Commerce Dashboard", layout="wide")

st.title("Real-Time E-Commerce Analytics Dashboard")

data_file = "data/serving/stream_output.json"

# cek file ada atau tidak
if not os.path.exists(data_file):
    st.warning("Data belum tersedia...")
    st.stop()

# baca data
data = []
with open(data_file, "r") as f:
    for line in f:
        data.append(json.loads(line))

df = pd.DataFrame(data)

# pastikan kolom ada
if df.empty:
    st.warning("Data kosong")
    st.stop()

# metrics
total_transactions = len(df)
total_revenue = (df["price"] * df["quantity"]).sum()
avg_transaction = total_revenue / total_transactions
total_cities = df["city"].nunique()

st.subheader("Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", total_transactions)
col2.metric("Total Revenue", f"${total_revenue}")
col3.metric("Avg Transaction", f"${int(avg_transaction)}")
col4.metric("Cities", total_cities)

st.divider()

# tabel data
st.subheader("Recent Transactions")
st.dataframe(df.tail(10))