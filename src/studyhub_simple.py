# Lazy & Study Hub: simple AI study planner and chat.

import csv
from datetime import datetime
from pathlib import Path

import ollama
import streamlit as st

# App settings
st.set_page_config(page_title="Lazy & Study Hub", page_icon="📚")
MODEL = "qwen2.5"
CSV_FILE = Path(__file__).with_name("study_plans.csv")

# Ask Qwen 2.5 for an answer
# Both Planner and Chat use this function.
def ask_ai(prompt):
    result = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return result["message"]["content"]

# Save a plan in CSV without showing the file on screen.
def save_plan(topics, hours, days, plan):
    new_file = not CSV_FILE.exists() or CSV_FILE.stat().st_size == 0
    with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if new_file:
            writer.writerow(["date", "topics", "hours_per_day", "days", "total_hours", "study_plan"])
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            topics, hours, days, hours * days, plan
        ])

# Choose Planner or Chat
page = st.sidebar.radio("Menu", ["Planner", "Chat"])

# Study Planner
if page == "Planner":
    st.title("📚 Study Planner")
    hours = st.slider("Hours per day", 1, 24, 3)
    days = st.number_input("Number of days", 1, 60, 7, step=1)
    topics = st.text_input("Study topics", placeholder="Python, Maths, Physics")

    if st.button("Generate Study Plan"):
        if not topics.strip():
            st.warning("Please enter your study topics.")
        else:
            total = hours * int(days)
            prompt = (f"Create a simple day-by-day study plan for {topics}. "
                      f"I can study {hours} hours per day for {int(days)} days. "
                      f"I have {total} hours total. Keep the plan within this time.")
            try:
                with st.spinner("Creating your study plan..."):
                    plan = ask_ai(prompt)
                st.subheader("Your AI-Generated Study Plan")
                st.markdown(plan)
                try:
                    save_plan(topics, hours, int(days), plan)
                except OSError as error:
                    st.warning(f"Plan created but not saved: {error}")
            except Exception as error:
                st.error(f"Ollama connection problem: {error}")

# Study Chat
else:
    st.title("💬 Study Chat")
    question = st.text_input("Ask a question")

    if st.button("Send"):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            try:
                with st.spinner("Getting your answer..."):
                    answer = ask_ai(question)
                st.write(answer)
            except Exception as error:
                st.error(f"Ollama connection problem: {error}")

# The CSV is saved beside this Python file, not displayed in the app.
# Run this file with: streamlit run studyhub_simple.py
# Created by Sheikh Raed, Tanush Saluja, and Akhilesh Kumar Kushwaha.
