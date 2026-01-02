import streamlit as st
st.title("Compound Interest Calculator")
st.write("### Input Data")
principal = st.number_input("Principal Amount", min_value=0.0, value=1000.0)
rate = st.number_input("Annual Interest Rate (in %)", min_value=0.0
, value=5.0)
times_compounded = st.number_input("Times Compounded Per Year", min_value=1, value=4)
years = st.number_input("Number of Years", min_value=1, value=10)  
loan=st.checkbox("Is this a loan?")
if loan:
    amount = principal * (1 + (rate / 100) / times_compounded) ** (times_compounded * years)
    st.write(f"### Total Amount to be Paid: ${amount:,.2f}")
    st.write(f"### Total Interest Paid: ${amount - principal:,.2f}")
else:
    amount = principal * (1 + (rate / 100) / times_compounded) ** (times_compounded * years)
    st.write(f"### Total Amount after {years} years: ${amount:,.2f}")
    st.write(f"### Total Interest Earned: ${amount - principal:,.2f}")  
