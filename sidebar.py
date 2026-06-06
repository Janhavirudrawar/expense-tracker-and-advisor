import streamlit as st 
from datetime import date
import database
import main
import ai_explainer
import pandas as pd

rows = database.get_expense()
df = pd.DataFrame(
    rows,
    columns=["ID", "Date", "Category", "Amount"]

)
df.to_csv("expenses.csv", index=False)




# add expense
@st.dialog("ADD EXPENSE")
def add_expense_dialog():

    category = st.text_input("Enter category of expense:")
    amount = st.number_input(
    "Amount",
    min_value=0,
    step=1
)
    if st.button("Save Expense"):
        database.add_expense(category, amount)
        st.success("Expense added succesfully!")

# if st.sidebar.button("➕ Add Expense"):
#     add_expense_dialog()

@st.dialog("ADD INCOME")
def add_income_dialog():

    category = st.text_input("Enter source of income:")
    amount = st.number_input(
    "Amount",
    min_value=0,
    step=1
)
    if st.button("Save Income"):
        database.add_income(category, amount)
        st.success("Income added succesfully!")

# if st.sidebar.button("➕ Add Income"):
#     add_income_dialog()

@st.dialog("Can I buy this?")
def can_i_buy_dialog():
    price =  st.number_input(
    "Enter price of the item:",
    min_value=0,
    step=1
    )
    if st.button("Check"):

        summary = main.can_i_buy_this(price)

        ai_text = ai_explainer.explain_decision(summary)

        st.subheader("🤖 AI Decision")

        if summary["decision"]["Status"] == "SAFE":
           st.success(ai_text)
        else:
           st.error(ai_text)

        with st.expander("📋 Show Detailed Analysis"):

            st.write(f"💰 Monthly Income: ₹{summary['Monthly_income']}")
            st.write(f"💸 Spent Till Today: ₹{summary['Spent_till_today']}")
            st.write(f"🏦 Balance Left: ₹{summary['Balance_left']}")
            st.write(f"🛒 Item Price: ₹{summary['Item_price']}")
            st.write(
            f"💳 Balance After Purchase: ₹{summary['Balance_after_purchasing']}"
           )
            st.write(f"📅 Days Passed: {summary['Days_passed']}")
            st.write(f"📅 Days Remaining: {summary['Days_remaining']}")
            st.write(
            f"📈 Current Daily Average: ₹{summary['Current_daily_avg']:.2f}"
           )
            st.write(
            f"📉 Daily Average After Purchase: ₹{summary['Daily_avg_after_purchasing']:.2f}"
          )

            st.write("Decision Details:")
            st.json(summary["decision"])


# if st.sidebar.button("💰 Can I Buy This?"):
#      can_i_buy_dialog()



# category wise expense
file = pd.read_csv("expenses.csv")
categories = file["Category"].unique()

@st.dialog("Category wise expense")
def category_wise():
    selected_category = st.selectbox("Select category",categories)
    filtered_data=file[file["Category"]== selected_category]
    if st.button("Show"):
        st.dataframe(filtered_data)

# if st.sidebar.button("category expense"):
#        category_wise()


# monthly insights
@st.dialog("Monthly Insights")
def month_insights():
    summary = main.monthly_insights()

    df = pd.DataFrame(
    summary.items(),
    columns=["Insight", "Value"]
    )

    st.table(df)

# if st.sidebar.button("Show monthly insights"):
#     month_insights()
    


def render_sidebar():

    st.sidebar.title("Actions")

    if st.sidebar.button("➕ Add Expense"):
        add_expense_dialog()

    if st.sidebar.button("➕ Add Income"):
        add_income_dialog()

    if st.sidebar.button("💰 Can I Buy This?"):
        can_i_buy_dialog()

    if st.sidebar.button("category expense"):
       category_wise()

    if st.sidebar.button("Show monthly insights"):
       month_insights()

    
