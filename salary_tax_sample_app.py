import streamlit as st
import pandas as pd

st.set_page_config(page_title="Salary Tax Calculator", layout="wide")

st.title("Salary Tax Calculator App")

st.write(
    "Enter client information, calculate tax automatically, and view a full taxation summary."
)

# ----------------------------
# Tax calculation function
# ----------------------------
def get_tax_rate(salary):
    if salary <= 30000:
        return 0.00
    elif salary <= 100000:
        return 0.15
    elif salary <= 500000:
        return 0.25
    elif salary <= 1000000:
        return 0.30
    else:
        return 0.35

def calculate_tax(salary):
    rate = get_tax_rate(salary)
    tax_amount = salary * rate
    net_amount = salary - tax_amount
    return rate, tax_amount, net_amount

# ----------------------------
# Session state to keep records
# ----------------------------
if "records" not in st.session_state:
    st.session_state.records = []

# ----------------------------
# Input form
# ----------------------------
with st.form("salary_form", clear_on_submit=True):
    st.subheader("Enter Client Details")

    col1, col2, col3 = st.columns(3)

    with col1:
        client_name = st.text_input("Client Name")
    with col2:
        company = st.text_input("Company")
    with col3:
        salary = st.number_input("Salary Amount", min_value=0.0, step=1000.0)

    submitted = st.form_submit_button("Add Record")

    if submitted:
        if client_name.strip() == "":
            st.warning("Please enter the client name.")
        elif company.strip() == "":
            st.warning("Please enter the company name.")
        else:
            rate, tax_amount, net_amount = calculate_tax(salary)

            record = {
                "Client Name": client_name,
                "Company": company,
                "Salary": salary,
                "Tax Rate": f"{rate*100:.0f}%",
                "Tax Amount": tax_amount,
                "Net Amount": net_amount
            }

            st.session_state.records.append(record)
            st.success(f"Record added for {client_name}")

# ----------------------------
# Show summary table
# ----------------------------
st.subheader("Taxation Summary")

if st.session_state.records:
    df = pd.DataFrame(st.session_state.records)

    # Format numeric columns
    display_df = df.copy()
    for col in ["Salary", "Tax Amount", "Net Amount"]:
        display_df[col] = display_df[col].map(lambda x: f"{x:,.0f}")

    st.dataframe(display_df, use_container_width=True)

    # Totals
    total_salary = df["Salary"].sum()
    total_tax = df["Tax Amount"].sum()
    total_net = df["Net Amount"].sum()

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Salary", f"{total_salary:,.0f}")
    c2.metric("Total Tax", f"{total_tax:,.0f}")
    c3.metric("Total Net Amount", f"{total_net:,.0f}")

    # Download CSV
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Summary as CSV",
        data=csv,
        file_name="taxation_summary.csv",
        mime="text/csv"
    )

    # Clear button
    if st.button("Clear All Records"):
        st.session_state.records = []
        st.rerun()
else:
    st.info("No records added yet.")