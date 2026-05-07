import streamlit as st
import pandas as pd
import numpy as np

st.header("Data Processing ")
# I need to add xls file upload and display the data in a table format
df=  pd.read_excel("data/Data sample.xlsx",nrows=5) # read the first 5 rows of the excel file
df= df.dropna() # drop any rows with missing values
df=df.drop_duplicates() # drop any duplicate rows
st.write(df) #display the processed data in a table format

