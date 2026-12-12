
import streamlit as st
import pandas as pd


# ==========================================
#       STUDENT GRADE MANAGER
# ==========================================

# Page Configuration

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# FUNCTION 1: Calculate Grade
# ==========================================

def calculate_grade(mark):

    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "F"


# ==========================================
# FUNCTION 2: Initialize Session State
# ==========================================

if "students" not in st.session_state:
    st.session_state.students = []


# ==========================================
# PAGE TITLE
# ==========================================

st.title("🎓 Student Grade Manager")

st.write(
    "Manage student marks, calculate grades "
    "and view class performance."
)

st.divider()


# ==========================================
# SECTION 1: ADD STUDENT
# ==========================================

st.subheader("➕ Add New Student")

with st.form("student_form"):

    student_name = st.text_input(
        "Student Name",
        placeholder="Enter student name"
    )

    student_mark = st.number_input(
        "Enter Student Mark",
        min_value=0.0,
        max_value=100.0,
        value=0.0,
        step=1.0
    )

    submitted = st.form_submit_button(
        "Add Student",
        use_container_width=True
    )

    if submitted:

        if student_name.strip() == "":
            st.error("Please enter the student name.")

        else:

            student = {
                "Name": student_name.strip(),
                "Mark": student_mark,
                "Grade": calculate_grade(student_mark)
            }

            st.session_state.students.append(student)

            st.success(
                f"{student_name} added successfully!"
            )


st.divider()


# ==========================================
# SECTION 2: DISPLAY STUDENT RECORDS
# ==========================================

st.subheader("📋 Student Records")

if len(st.session_state.students) > 0:

    df = pd.DataFrame(st.session_state.students)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No student records available. Add a student to get started.")


st.divider()


# ==========================================
# SECTION 3: CLASS STATISTICS
# ==========================================

st.subheader("📊 Class Performance")


if len(st.session_state.students) > 0:

    marks = [
        student["Mark"]
        for student in st.session_state.students
    ]

    class_average = sum(marks) / len(marks)

    highest_mark = max(marks)

    lowest_mark = min(marks)

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            label="Class Average",
            value=f"{class_average:.2f}"
        )

    with col2:

        st.metric(
            label="Highest Mark",
            value=f"{highest_mark:.2f}"
        )

    with col3:

        st.metric(
            label="Lowest Mark",
            value=f"{lowest_mark:.2f}"
        )

else:

    st.warning(
        "Add student records to view class statistics."
    )


st.divider()


# ==========================================
# SECTION 4: GRADE DISTRIBUTION
# ==========================================

st.subheader("📈 Grade Distribution")

if len(st.session_state.students) > 0:

    grade_counts = df["Grade"].value_counts()

    st.bar_chart(grade_counts)

    st.write(
        f"Total Students: {len(st.session_state.students)}"
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Student Grade Manager | Built with Python and Streamlit"
)
