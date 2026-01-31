import streamlit as st
import pandas as pd

st.title("'Data Science and AI Batch 05")

name = st.text_input("Enter your name:")

if name:
    st.write(f"Hello, {name}! Welcome to our AI Class!")


age = st.slider("Select your Age: ",0,100,25) #default; start from 25

st.write(f" {name}, Do remember that your age is {age}")

options = ["Python", "Java", "C++", "JavaScript"]
           
choice = st.selectbox("Choose your favourite language:", options)

st.write(f"You selected {choice}.")

data = {
    "Name" : ["John", "Jane", "Jake", "Jill"],
    "Age" : [20,30,40,50],
    "City" : [ "New york", "los angeles", "chicago", "houston"]
}

df = pd.DataFrame(data)

df.to_csv("sample.csv")

st.write(df)

uploaded_file = st.file_uploader("choose a CSV file", type = "csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write(df)