import streamlit as st
import json, os
from datetime import date

st.title("💰 Expense Tracker")
st.write("Python Capstone Project | Manju V R")

FILE = "expenses.json"

def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)

def save(data):
    with open(FILE,"w") as f:
        json.dump(data,f,indent=4)

title = st.text_input("Item Name")
amount = st.number_input("Amount", min_value=0.0)
category = st.selectbox("Category", ["Food","Travel","Study","Other"])

if st.button("Add Expense"):
    if title:
        data = load()
        data.append({"title":title,"amount":amount,"category":category,"date":str(date.today())})
        save(data)
        st.success("✅ Expense Added!")
    else:
        st.error("Item peru kodukku!")

st.subheader("All Expenses")
data = load()
total = 0
for e in data:
    st.write(f"{e['date']} | {e['title']} | {e['category']} | Rs.{e['amount']}")
    total += e['amount']
st.write(f"**Total Spent: Rs.{total}**")
