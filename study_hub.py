import csv
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List

import ollama
import streamlit as st

CSV_PATH = Path(__file__).resolve().parent / "study_plans.csv"
CSV_FIELDS = [
    "timestamp",
    "hours_per_day",
    "days",
    "total_hours",
    "topics",
    "topic_hours",
    "schedule",
]


def parse_topics(raw_topics: str) -> List[str]:
    """Split comma-, semicolon-, or newline-separated topics and remove case-insensitive duplicates."""
    normalized = raw_topics.replace(";", ",").replace("\n", ",")
    seen = set()
    cleaned: List[str] = []
    for part in normalized.split(","):
        topic = part.strip()
        if not topic:
            continue
        key = topic.lower()
        if key not in seen:
            seen.add(key)
            cleaned.append(topic)
    return cleaned


def validate_study_inputs(hours_per_day: int, days: int, topics: List[str]) -> None:
    """Validate study bounds (1-24 hrs/day, 1-60 days) and non-empty topic list."""
    if not (1 <= hours_per_day <= 24):
        raise ValueError("Hours per day must be between 1 and 24.")
    if not (1 <= days <= 60):
        raise ValueError("Days must be between 1 and 60.")
    if not topics:
        raise ValueError("Please enter at least one study topic.")


def calculate_total_hours(hours_per_day: int, days: int) -> int:
    """Compute total available study hours deterministically."""
    return hours_per_day * days


def allocate_schedule(hours_per_day: int, days: int, topics: List[str]) -> List[Dict[str, str]]:
    """Allocate 1-hour blocks across topics in O(H) round-robin order."""
    validate_study_inputs(hours_per_day, days, topics)
    schedule: List[Dict[str, str]] = []
    block_idx = 0
    topic_count = len(topics)

    for day in range(1, days + 1):
        row: Dict[str, str] = {"Day": str(day)}
        for hour in range(1, hours_per_day + 1):
            row[f"Hour {hour}"] = topics[block_idx % topic_count]
            block_idx += 1
        schedule.append(row)

    return schedule


def summarize_topic_hours(schedule: List[Dict[str, str]], topics: List[str]) -> Dict[str, int]:
    """Count total allocated one-hour blocks per topic."""
    summary = {topic: 0 for topic in topics}
    for row in schedule:
        for key, value in row.items():
            if key != "Day" and value in summary:
                summary[value] += 1
    return summary


def save_plan_to_csv(
    hours_per_day: int,
    days: int,
    total_hours: int,
    topics: List[str],
    topic_summary: Dict[str, int],
    schedule: List[Dict[str, str]],
    csv_path: Path = CSV_PATH,
) -> None:
    """Append a generated study plan record to study_plans.csv."""
    file_exists = csv_path.exists() and csv_path.stat().st_size > 0
    with csv_path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        if not file_exists:
            writer.writeheader()
        writer.writerow(
            {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "hours_per_day": hours_per_day,
                "days": days,
                "total_hours": total_hours,
                "topics": ", ".join(topics),
                "topic_hours": json.dumps(topic_summary),
                "schedule": json.dumps(schedule),
            }
        )


def load_recent_plans(csv_path: Path = CSV_PATH, limit: int = 5) -> List[Dict[str, str]]:
    """Read the most recent saved study plans (newest first)."""
    if not csv_path.exists():
        return []
    with csv_path.open("r", newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    return list(reversed(rows[-limit:]))


def main() -> None:
    st.set_page_config(page_title="Lazy & Study Hub", page_icon="📚", layout="wide")
    page = st.sidebar.radio("Menu", ["Planner", "Chat"])

    if page == "Planner":
        st.title("📚 Study Planner")
        st.caption("Deterministic Python Study Scheduler with CSV History & Optional Qwen 2.5 Tips")

        col1, col2 = st.columns(2)
        with col1:
            hours_per_day = st.slider("Hours/day", 1, 24, 3)
        with col2:
            days = st.number_input("Days", min_value=1, max_value=60, value=7, step=1)

        raw_topics = st.text_area(
            "Study topics (comma, semicolon, or newline separated)",
            value="Recursion, Exception Handling, OOP Basics",
            height=80,
        )
        include_ai_tips = st.checkbox("Include optional Qwen 2.5 study tips (via Ollama)", value=False)

        if st.button("Generate", type="primary"):
            try:
                topics = parse_topics(raw_topics)
                validate_study_inputs(int(hours_per_day), int(days), topics)
                total_hours = calculate_total_hours(int(hours_per_day), int(days))
                schedule = allocate_schedule(int(hours_per_day), int(days), topics)
                topic_summary = summarize_topic_hours(schedule, topics)

                save_plan_to_csv(
                    int(hours_per_day),
                    int(days),
                    total_hours,
                    topics,
                    topic_summary,
                    schedule,
                )

                st.success(f"Generated {total_hours}-hour deterministic schedule ({hours_per_day} hrs/day × {days} days) and saved to study_plans.csv.")

                st.subheader("Topic-Wise Hour Allocation")
                summary_rows = [{"Topic": k, "Allocated Hours": v} for k, v in topic_summary.items()]
                st.table(summary_rows)

                st.subheader("Daily Study Schedule")
                st.dataframe(schedule, use_container_width=True, hide_index=True)

                if include_ai_tips:
                    st.subheader("Optional Qwen 2.5 Study Tips")
                    try:
                        response = ollama.chat(
                            model="qwen2.5",
                            messages=[
                                {
                                    "role": "user",
                                    "content": (
                                        f"Give concise, practical study tips for these topics: {', '.join(topics)}. "
                                        f"Do not change the schedule of {hours_per_day} hours/day for {days} days ({total_hours} total hours)."
                                    ),
                                }
                            ],
                        )
                        st.write(response["message"]["content"])
                    except Exception as ai_err:
                        st.warning(f"Ollama/Qwen 2.5 unavailable ({ai_err}). Your Python schedule is still saved.")
            except ValueError as val_err:
                st.error(str(val_err))
            except OSError as io_err:
                st.error(f"CSV file error: {io_err}")

        st.divider()
        st.subheader("Recent Saved Plans (study_plans.csv)")
        try:
            recent = load_recent_plans()
            if recent:
                display_rows = [
                    {
                        "Timestamp": r["timestamp"],
                        "Hours/Day": r["hours_per_day"],
                        "Days": r["days"],
                        "Total Hours": r["total_hours"],
                        "Topics": r["topics"],
                        "Topic Hours": r["topic_hours"],
                    }
                    for r in recent
                ]
                st.dataframe(display_rows, use_container_width=True, hide_index=True)
                st.download_button(
                    label="Download study_plans.csv",
                    data=CSV_PATH.read_text(encoding="utf-8"),
                    file_name="study_plans.csv",
                    mime="text/csv",
                )
            else:
                st.info("No saved plans yet. Click Generate to create study_plans.csv.")
        except OSError as io_err:
            st.error(f"Could not read study_plans.csv: {io_err}")

    else:
        st.title("💬 Study Chat")
        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []

        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

        question = st.text_input("Ask a study or programming question")
        if st.button("Send", type="primary"):
            cleaned_q = question.strip()
            if not cleaned_q:
                st.warning("Please enter a question before sending.")
            else:
                st.session_state.chat_history.append({"role": "user", "content": cleaned_q})
                try:
                    response = ollama.chat(model="qwen2.5", messages=st.session_state.chat_history)
                    reply = response["message"]["content"]
                    st.session_state.chat_history.append({"role": "assistant", "content": reply})
                    st.rerun()
                except Exception as ai_err:
                    st.error(f"Ollama/Qwen 2.5 error: {ai_err}")


if __name__ == "__main__":
    main()

# By Codeplan: Sheikh Raed Salah (S26CSEU2428), Tanush Saluja (S26CSEU2319), and Akhilesh Kumar Kushwaha (S26CSEU2427)