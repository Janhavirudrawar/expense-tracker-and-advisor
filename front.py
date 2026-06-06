
import streamlit as st 
import sidebar
import database
import main
import pandas as pd




st.set_page_config("Expense Advisior Dashboard" , layout="wide")
st.title("📊Expense Tracker & Advisor")

sidebar.render_sidebar()

# metrics

balance_remaining = database.remaining_amount()
_, _, monthly_expense = main.most_spent()
monthly_income = main.month_income()

col1 ,col2 , col3 = st.columns(3)
col1.metric("Remaining Balance" , f"{balance_remaining}")
col2.metric("Month Expense" , f"{monthly_expense}")
col3.metric("Month Income" , f"{monthly_income}")


st.markdown("---")

rows = database.get_expense()

df = pd.DataFrame(
    rows,
    columns=["ID", "Date", "Category", "Amount"]
)

daily_expense = (
    df.groupby("Date")["Amount"]
    .sum()
    .reset_index()
)   

st.subheader("Expense Graph")

st.line_chart(
    daily_expense,
    x="Date",
    y="Amount"
)

st.subheader("Expense data")

st.table(df)