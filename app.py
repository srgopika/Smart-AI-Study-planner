import streamlit as st
from datetime import datetime, timedelta
from planner import generate_study_plan
from utils import get_study_tips
st.set_page_config(page_title="Smart Study Planner", layout="centered")
st.title("Smart Study Planner")
st.markdown("Study Schedule Generator")
st.sidebar.header("Plan Your Study")
subjects_input = st.sidebar.text_area("Subjects (one per line)","Maths\nPhysics\nChemistry\nEnglish\nComputer Science\nPsychology\nHome Science\nSpanish",height=160)
subjects_list = [s.strip() for s in subjects_input.split("\n") if s.strip()]
exam_date = st.sidebar.date_input("Exam Date", value=datetime.today() + timedelta(days=25))
daily_hours = st.sidebar.slider("Available Study Hours Per Day", 1, 10, 4)

st.sidebar.markdown("Subject Priority")
priorities = {}
for sub in subjects_list:
    priorities[sub] = st.sidebar.selectbox(f"{sub}", ["High", "Medium", "Low"], index=1, key=sub)

if st.sidebar.button("Generate Study Plan", type="primary"):
    if not subjects_list:
        st.error("Please enter at least one subject")
    else:
        today = datetime.today().date()
        days_left = (exam_date - today).days
        if days_left <= 0:
            st.error("Exam date must be in the future!")
        else:
            with st.spinner("Creating your study plan..."):
                plan = generate_study_plan(subjects_list, priorities, days_left, daily_hours)
                st.success(f"Plan Generated for next {days_left} days")
                st.subheader("Your Study Schedule")
                for day, tasks in plan.items():
                    st.markdown(f"**{day}**")
                    for task in tasks:
                        st.markdown(f"• {task}")
                    st.markdown("---")
                st.subheader("Summary")
                total_hrs = sum(sum(int(t.split('(')[1].split('h')[0]) for t in tasks) for tasks in plan.values())
                st.info(f"Total Study Hours in Plan: {total_hrs} hours")
                st.subheader("Study Tips")
                for tip in get_study_tips(subjects_list, daily_hours):
                    st.markdown(f"• {tip}")
st.caption("Smart Study Planner")