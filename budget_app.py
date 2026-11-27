import streamlit as st


CATEGORIES = ["Food", "Transport", "Other"]

if "expenses" not in st.session_state:
    st.session_state.expenses = []

st.title("Personal Finance Tracker")
st.caption("Track your daily expenses")

with st.sidebar:
    st.header("Add new expense")
    name = st.text_input("Expense name", placeholder="Coffee, lunch")
    amount = st.number_input("Amount", min_value=0.0, format="%.2f")
    category = st.selectbox("Category", CATEGORIES)

    add_clicked = st.button("Add expense")
    clear_clicked = st.button("Clear all")

if add_clicked:
    if name.strip() == "":
        st.warning("Please enter an expense name.")
    elif amount <= 0:
        st.warning("Amount must be greater than 0.")
    else:
        st.session_state.expenses.append(
            {"Name": name.strip(), "Amount": amount, "Category": category}
        )
        st.success(f"Added: {name.strip()} ({amount:.2f})")

if clear_clicked:
    st.session_state.expenses = []
    st.info("All expenses were cleared.")

selected = st.selectbox("Filter by category", ["All"] + CATEGORIES)

if selected == "All":
    visible = st.session_state.expenses
else:
    visible = [x for x in st.session_state.expenses if x["Category"] == selected]

total = sum(x["Amount"] for x in visible)
st.metric("Total spent", f"{total:.2f}")

if visible:
    st.dataframe(visible)
else:
    st.info("No expenses to show yet.")