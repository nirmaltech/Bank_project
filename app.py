import streamlit as st
from bank import Bank

Bank.setup()   # create DB table automatically

st.set_page_config(page_title="Bank App")
st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox(
    "Choose Action",
    ["Create Account", "Deposit", "Withdraw", "Show Details"]
)

# -------------------------
# Create Account
# -------------------------
if menu == "Create Account":

    name = st.text_input("Name")
    age = st.number_input("Age", 0)
    email = st.text_input("Email")
    pin = st.text_input("PIN", type="password")

    if st.button("Create"):
        user, msg = Bank.create_account(name, int(age), email, int(pin))
        st.success(msg)
        if user:
            st.info(f"Account Number: {user['accountNo.']}")


# -------------------------
# Deposit
# -------------------------
elif menu == "Deposit":

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amt = st.number_input("Amount", 1)

    if st.button("Deposit"):
        success, msg = Bank.deposit(acc, int(pin), int(amt))
        st.success(msg) if success else st.error(msg)


# -------------------------
# Withdraw
# -------------------------
elif menu == "Withdraw":

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amt = st.number_input("Amount", 1)

    if st.button("Withdraw"):
        success, msg = Bank.withdraw(acc, int(pin), int(amt))
        st.success(msg) if success else st.error(msg)


# -------------------------
# Show Details
# -------------------------
elif menu == "Show Details":

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show"):
        user = Bank.find_user(acc, int(pin))
        if user:
            st.json(user)
        else:
            st.error("User not found")
