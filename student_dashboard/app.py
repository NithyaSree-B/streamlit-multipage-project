import streamlit as st

st.set_page_config(
    page_title="Student Dashboard", 
    page_icon=":mortar_board:",
    layout="centered",
    initial_sidebar_state="collapsed"
)
st.title("Student Dashboard")
st.header("Welcome to the Student Dashboard!")
st.subheader("Here you can find all the information about your courses, grades, and upcoming events.")
#side bar
#st.sidebar.title("Navigation")
#options=st.sidebar.selectbox("Go to",["login","register"])
#if options=="login":
#    st.subheader("Login")
#    username=st.text_input("Username")
#    password=st.text_input("Password",type="password")
#   if st.button("Login"):
#        st.success(f"Welcome back, {username}!")
#elif options=="register":
#    st.subheader("Register")
#    new_username=st.text_input("Choose a username")
 #   new_password=st.text_input("Choose a password",type="password")
  #  if st.button("Register"):
   #     st.success(f"Account created for {new_username}! ")'''

#student Personal Information
st.markdown("### Personal Information")
st.image("images/student.jpg", caption="Student Photo", width=400)
st.image("https://static.vecteezy.com/system/resources/thumbnails/024/295/121/small/school-boy-with-books-illustration-ai-generative-free-photo.jpg")
#Student Intro Video
st.video("video/anime.mp4",width=600)
st.video("https://youtu.be/D1eL1EnxXXQ?si=i1vKpjUicj4GfJSv",width=600)
#student audio
st.audio("audio/beep.mp3")
#student details- student voice
name=st.audio_input("Please say your name")
roll_number=st.audio_input("Please say your roll number")

#upload thr student details  in a csv file and display the details in a table format
import pandas as pd
import numpy as np
#create a sample dataframe with student details
Student_details=st.file_uploader("Upload your details in a CSV file", type=["csv"],key="student_details")
if Student_details is not None:
    df= pd.read_csv(Student_details)
    st.dataframe(df)
    