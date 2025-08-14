import streamlit as st
import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
from datetime import date

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",  # change this
        database="expense_tracker"
    )

# Insert Expense 
def add_expense(date_value, category, description, amount):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO expenses (date, category, description, amount) VALUES (%s, %s, %s, %s)",
                   (date_value, category, description, amount))
    conn.commit()
    conn.close()

# Fetch Expenses 
def fetch_expenses():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM expenses ORDER BY date DESC", conn)
    conn.close()
    return df

# Streamlit UI
st.title("💰 Personal Expense Tracker")

menu = ["Add Expense", "View Expenses & Insights"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Add Expense":
    st.subheader("Add New Expense")
    date_value = st.date_input("Date", value=date.today())
    category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Other"])
    description = st.text_input("Description")
    amount = st.number_input("Amount", min_value=0.0, format="%.2f")

    if st.button("Add Expense"):
        if description and amount > 0:
            add_expense(date_value, category, description, amount)
            st.success("✅ Expense Added Successfully!")
        else:
            st.error("Please fill all fields correctly.")

elif choice == "View Expenses & Insights":
    st.subheader("Expense History & Analysis")
    df = fetch_expenses()

    if not df.empty:
        st.dataframe(df)

        # Summary
        total_spent = df['amount'].sum()
        st.metric("Total Spent", f"₹ {total_spent:,.2f}")

        # Category-wise Chart
        category_summary = df.groupby("category")["amount"].sum()
        fig, ax = plt.subplots()
        category_summary.plot(kind='bar', ax=ax)
        ax.set_ylabel("Amount Spent (₹)")
        ax.set_title("Expenses by Category")
        st.pyplot(fig)

        # Monthly trend
        df['month'] = pd.to_datetime(df['date']).dt.to_period('M')
        monthly_summary = df.groupby('month')["amount"].sum()
        fig2, ax2 = plt.subplots()
        monthly_summary.plot(kind='line', marker='o', ax=ax2)
        ax2.set_ylabel("Amount Spent (₹)")
        ax2.set_title("Monthly Spending Trend")
        st.pyplot(fig2)
    else:
        st.info("No expenses recorded yet.")
