import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os

FILE_NAME = "expenses.csv"
COLUMNS = ["Date", "Category", "Amount", "Description"]

if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=COLUMNS)
    df.to_csv(FILE_NAME, index=False)

st.title("💰 Expense Tracker")

# Add new expense
st.header("➕ Add New Expense")
date = st.date_input("Date", datetime.today())
category = st.text_input("Category (e.g., Food, Transport, Shopping)")
amount = st.number_input("Amount", min_value=0.0)
description = st.text_input("Description")

if st.button("Add Expense"):
    new_expense = pd.DataFrame([[date, category, amount, description]], columns=COLUMNS)
    df = pd.read_csv(FILE_NAME)
    df = pd.concat([df, new_expense], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)
    st.success("✅ Expense added successfully!")

# View expenses
st.header("📋 All Expenses")
df = pd.read_csv(FILE_NAME)
st.dataframe(df)

# Analyze expenses
if not df.empty:
    st.header("📊 Spending by Category")
    category_summary = df.groupby("Category")["Amount"].sum()
    st.bar_chart(category_summary)

    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.to_period("M")
    monthly_summary = df.groupby("Month")["Amount"].sum()
    st.header("📈 Monthly Expense Trend")
    st.line_chart(monthly_summary)
