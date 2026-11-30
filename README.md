```markdown
# 📚 Lazy & Study Hub — Milestone 2

> **Stop guessing

```

how to split your study hours. Let Python do the math, and let local AI answer your doubts. ⚡

[https://img.shields.io/badge/Course-2026CSAE100-13294B?style=for-the-badge]
[https://img.shields.io/badge/Python-3.10+-1D6F7A?style=for-the-badge&logo=python&logoColor=white]
[https://img.shields.io/badge/UI-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white]
[https://img.shields.io/badge/Local_AI-Qwen_2.5-D9822B?style=for-the-badge]
[https://img.shields.io/badge/Unit_Tests-9%2F9_Passing-2EA44F?style=for-the-badge]

Built for **Computational Thinking and Programming (`2026CSAE100`)** at **Bennett University** *(School of Computer Science, Engineering and Technology • AY 2026–27)*.

---

## 🎯 Why We Built This

Exam week hits, you've got `3 hours a day` for `7 days`, and five different Python topics staring at you.

In our **Milestone 1 prototype** (`src/original_app_reference.py`), we asked a local LLM (`qwen2.5`) to build the timetable directly—and it confidently told us *"Daily Study: 7 hours"* when we literally entered **3 hours/day**. 🤦‍♂️

So for **Milestone 2**, we fixed the root problem properly:

* **🐍 Pure Python owns the math & schedule** — deterministic $O(H)$ round-robin allocation, strict bounds, zero hallucinations.
* **🤖 Local Qwen 2.5 owns explanations & optional tips** — helpful when you're stuck, completely optional when you're offline.
* **💾 `study_plans.csv` remembers everything** — no database bloat, instant history, one-click CSV export.

---

## ✨ What It Actually Does

* **🗓️ Deterministic Study Planner (`allocate_schedule`)**
Converts `hours_per_day (1–24)` × `days (1–60)` into exact **1-hour blocks** (up to `1,440` hours) using modular indexing `topics[i % len(topics)]`—so every topic gets $\lfloor H/m \rfloor$ or $\lceil H/m \rceil$ hours with **max skew $\le 1$ hour**.
* **🧹 Smart Topic Cleaner (`parse_topics`)**
Paste topics separated by commas, semicolons, or newlines—it strips junk whitespace and removes case-insensitive duplicates in $O(k)$ time using a `set`, while keeping your original order.
* **🛡️ Bulletproof Input Guards (`validate_study_inputs`)**
Catches empty topic lists and out-of-range numbers (`25 hrs/day`, `0 days`) with clean `ValueError` feedback instead of crashing.
* **📊 Topic-Hour Breakdown (`summarize_topic_hours`)**
Instantly totals how many hours each subject receives before you even start studying.
* **📁 Local CSV Persistence (`save_plan_to_csv`, `load_recent_plans`)**
Appends every generated plan to `study_plans.csv`, displays the **5 most recent plans** newest-first, and lets you download the CSV right from the UI.
* **💬 Multi-Turn Study Chat (Ollama + `qwen2.5`)**
Stuck on recursion, sets vs. lists, or OOP? Ask right inside the same app with `st.session_state` chat memory.

---

## 🗂️ Repository Map

| Path | What's Inside |
| --- | --- |
| `src/app.py` | 🚀 Main Milestone 2 Streamlit app (Planner + CSV History + Study Chat) |
| `src/studyhub_core.py` | 🧠 Pure-Python core: parsing, validation, $O(H)$ scheduler, summaries & CSV I/O |
| `src/original_app_reference.py` | 🕰️ Original Milestone 1 prototype (`app1.py`) kept for evaluation traceability |
| `tests/test_studyhub_core.py` | ✅ Automated `unittest` suite (**9/9 passing**) |
| `study_plans.csv` | 💾 Saved study plan records (`timestamp, hours_per_day, days, total_hours, topics, topic_hours, schedule`) |
| `requirements.txt` | 📦 Dependencies (`streamlit`, `ollama`) |
| `Lazy_and_Study_Hub_Milestone_2_Presentation.pptx` | 🎞️ 9-slide Milestone 2 evaluation deck |
| `Lazy_and_Study_Hub_Milestone_2_Report.docx` | 📄 Full Milestone 2 project report |

---

## ⚡ Quick Start

### 1️⃣ Clone & Set Up Environment

```bash
git clone [https://github.com/star-light-bit/personal-study-ai-planner-by-code-plan-.git](https://github.com/star-light-bit/personal-study-ai-planner-by-code-plan-.git)
cd personal-study-ai-planner-by-code-plan-

python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

```

### 2️⃣ Spin Up Local AI *(Optional — for Study Chat & AI Tips)*

```bash
ollama pull qwen2.5
ollama serve

```

> 💡 **Works Offline:** Even if Ollama isn't running, the Python Study Planner, validation, and `study_plans.csv` history work 100% locally.

### 3️⃣ Launch the App

```bash
streamlit run src/app.py

```

### 4️⃣ Run the Automated Tests (`9/9`)

```bash
python3 -m unittest discover -s tests -v

```

1. `3 × 7 = 21` normal total hours calculation
2. `24 × 60 = 1,440` upper-boundary calculation
3. Mixed delimiters (`,`, `;`, `\n`) + case-insensitive deduplication
4. Empty topic list raises `ValueError`
5. Out-of-range `25 hrs/day` raises `ValueError`
6. `3` topics across `21` blocks → `7` hours each
7. `1` topic across `4` blocks → all `4` blocks assigned cleanly
8. Writing header + plan record to temporary `study_plans.csv`
9. Reading CSV history returns newest record first

---

## 👥 Team & Roles

| Team Member | Enrollment No. | Batch / Sec | Role & Contribution |
| --- | --- | --- | --- |
| **Sheikh Raed Salah** | `S26CSEU2428` | `Batch 68 / S34` | 🏗️ **Project Lead** — Directed architecture, evaluated feasibility, co-developed core Python code, and led technical review. |
| **Tanush Saluja** | `S26CSEU2319` | `Batch 66 / S33` | 💻 **Co-Developer** — Collaborated on research, modular structure, code refinement, and final submission review. |
| **Akhilesh Kumar Kushwaha** | `S26CSEU2427` | `Batch 68 / S3` | 📝 **Report & Presentation Lead** — Authored the Milestone 2 report, 9-slide deck, and packaged the final submission. ([GitHub Portfolio]([Add Your GitHub Portfolio URL])) |

---
