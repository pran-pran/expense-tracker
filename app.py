import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt
from datetime import datetime

# CSV file path
DATA_FILE = "expenses.csv"

# Budget input (for alerts)
budget = st.sidebar.number_input("💡 Set Monthly Budget", min_value=0.0, step=100.0)

# Create file if doesn't exist
if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=["Date", "Category", "Amount"])
    df.to_csv(DATA_FILE, index=False)

# Load data
def load_data():
    return pd.read_csv(DATA_FILE)

# Save data
def save_data(new_data):
    df = load_data()
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)

# ---- Streamlit UI ----
st.title("💰 Personal Expense Tracker")

# Form to add expense
st.subheader("Add a New Expense")
with st.form("expense_form"):
    date = st.date_input("Date", datetime.today())
    category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Bills", "Other"])
    amount = st.number_input("Amount", min_value=0.0, step=0.01)
    submitted = st.form_submit_button("Add Expense")

    if submitted:
        new_entry = pd.DataFrame({
            "Date": [date],
            "Category": [category],
            "Amount": [amount]
        })
        save_data(new_entry)
        st.success("Expense added!")

# Load and show data
df = load_data()

st.subheader("📜 Expense History")
st.dataframe(df)


# Monthly breakdown filter
if not df.empty:
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.to_period("M")

    months = sorted(df["Month"].astype(str).unique(), reverse=True)
    selected_month = st.selectbox("📅 Select Month", months)

    month_data = df[df["Month"] == selected_month]

    # Show monthly total
    monthly_total = month_data["Amount"].sum()
    st.write(f"**Total for {selected_month}:** ₹{monthly_total:.2f}")

    # Budget alert
    if budget > 0 and monthly_total > budget:
        st.error(f"🚨 Alert! You exceeded your budget of ₹{budget:.2f}.")

    # Expenses by category (bar + pie)
    if not month_data.empty:
        category_sum = month_data.groupby("Category")["Amount"].sum()

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Bar Chart")
            fig, ax = plt.subplots()
            category_sum.plot(kind="bar", ax=ax, color="skyblue")
            ax.set_ylabel("Amount")
            st.pyplot(fig)

        with col2:
            st.subheader("Pie Chart")
            fig, ax = plt.subplots()
            category_sum.plot(kind="pie", ax=ax, autopct='%1.1f%%')
            st.pyplot(fig)

    # Export data
    st.subheader("📤 Export Data")
    csv_export = month_data.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download CSV",
        data=csv_export,
        file_name=f"expenses_{selected_month}.csv",
        mime="text/csv"
    )

else:
    st.info("No expenses recorded yet.")