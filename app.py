import streamlit as st
from datetime import date

st.title("🚆 Railway Ticket Reservation System")

st.write("Fill the form to book your ticket")

name = st.text_input("Passenger Name")
age = st.number_input("Age", min_value=1, max_value=100)
gender = st.selectbox("Gender", ["Male", "Female", "Other"])

from_station = st.text_input("From Station")
to_station = st.text_input("To Station")

journey_date = st.date_input("Date of Journey", min_value=date.today())

train = st.selectbox("Select Train", ["Express", "Superfast", "Passenger"])
ticket_class = st.selectbox("Class", ["Sleeper", "AC", "General"])

if st.button("Book Ticket"):
    st.success("✅ Ticket Booked Successfully!")
    st.subheader("Ticket Details")
    st.write("Name:", name)
    st.write("Age:", age)
    st.write("Gender:", gender)
    st.write("From:", from_station)
    st.write("To:", to_station)
    st.write("Date:", journey_date)
    st.write("Train:", train)
    st.write("Class:", ticket_class)
    