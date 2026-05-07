import streamlit as st

#ui components- display elements
st.title("Welcome to Student Dashboard")
st.header("This is a simple dashboard for students to manage their courses and assignments.")
st.subheader("Student Dashboard Features:")
st.markdown("<h1 style ='color:blue'>Course Management</h1>", unsafe_allow_html=True)
st.text("Easily add, remove, and viw your courses.")
# data display elements 
st.subheader("Course List")
courses = ["Math 101",  "History 202", "Science 303", "Computer Science 404"]
st.table(courses,border=True,width ="content")
st.subheader("Assignment Metrics")
marks={"math 101": 85, "History 202": 90, "Science 303": 78, "Computer Science 404": 92}
st.table(marks,border=True,width ="content")
st.subheader("Overall Performance")
average_mark=sum(marks.values())/len(marks)
st.metric("Average Marks", f"{average_mark:.2f}")
st.metric("Total Courses", len(courses))
st.text(f"Average Marks: {average_mark:.2f}")

# reading and displaying JSON data
json_data = {
    "name": "John Doe",
    "age": 20,
    "email": "john.doe@example.com",
    "courses": ["Math 101", "History 202", "Science 303", "Computer Science 404"]
}
st.json(json_data)
#interactive elements - buttons and forms and input fields
st.subheader("course Registration")
name = st.text_input("Name")
course = st.multiselect("Select Course", ["Math 101", "History 202", "Science 303", "Computer Science 404"] )
Email = st.text_input("Email")
start_date = st.date_input("Start Date")
schedule_Time = st.time_input("Schedule Time")
Enter_Comments = st.text_area("Enter Comments")
rate_course = st.slider("Rate the Course", 1, 10)
select_slider= st.select_slider("Select Course Difficulty", options=["Easy", "Medium", "Hard"])
terms = st.checkbox("I agree to the terms and conditions to enroll in the course")
if st.button("Submit Registration "):
    if not name or not course or not Email:
        st.error("Please fill in all the required fields.(Name, Course, Email)")
    elif not terms:
        st.error("Please agree to the terms and conditions to enroll in the course.")
    else:

        st.success(f"Course registration successful for {name}with the {Email} for the  {course}!")
        st.balloons()
        st.snow()