
import streamlit as st
import pandas as pd

# Load CSV file
@st.cache_data
def load_data():
    return pd.read_csv("/home/rgukt-basar/Downloads/datascience/final_allocation.csv")  # keep the CSV in same folder

allocation_df = load_data()

st.title("🎓 Student Allocation Search")
st.write("Enter your **UniqueID** to check your allocation details.")

# Input box
uid_input = st.text_input("Enter UniqueID:")

if st.button("Search"):
    if uid_input:
        try:
            uid = int(uid_input)  # convert to integer
            student_row = allocation_df[allocation_df["UniqueID"] == uid]

            if student_row.empty:
                st.error("❌ No record found for this UniqueID.")
            else:
                st.success("✅ Student record found!")
                st.dataframe(student_row)  # show record in nice table

                # Show as dictionary too
                st.json(student_row.to_dict(orient="records")[0])

        except ValueError:
            st.error("⚠️ Please enter a valid numeric UniqueID.")
    else:
        st.warning("⚠️ Please enter a UniqueID.")

