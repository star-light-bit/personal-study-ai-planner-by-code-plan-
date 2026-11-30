# 📚 Lazy & Study Hub

**Deterministic Python Study Scheduler & Local Qwen 2.5 Study Assistant**  
*Bennett University • Computational Thinking and Programming (`2026CSAE100`) • Academic Year 2026–27*

> **Stop letting an LLM guess your timetable.**  
> Python handles the scheduling math with zero drift — local Qwen 2.5 handles your study doubts.

---

## 🎯 Why Milestone 2?

In our **Milestone 1 prototype** (`src/original_app_reference.py`), `qwen2.5` generated the entire study plan as free-form text—and confidently printed *"Daily Study: 7 hours"* for a **3 hours/day** input.

**Milestone 2** separates deterministic computation from AI assistance:

| Aspect | ❌ Milestone 1 Prototype | ✅ Milestone 2 Architecture |
| :--- | :--- | :--- |
| **Scheduling Math** | Free-form LLM output (arithmetic drift) | Deterministic $O(H)$ Python round-robin loop |
| **Input Validation** | None — empty strings sent to Ollama | Strict domain guards (`1–24` hrs/day, `1–60` days) |
| **Topic Handling** | Raw uncleaned string | Case-insensitive `set` deduplication, order preserved |
| **Persistence** | Lost on Streamlit rerun | Appended to `study_plans.csv` (last 5 shown + export) |
| **Offline Mode** | Broken without Ollama | Planner & CSV history work **100% offline** |
| **Verification** | Manual trial only | **9/9** automated `unittest` cases passing |

---

## 🧭 Architecture

```mermaid
flowchart LR
    U["🎓 Student"] --> UI["🎈 Streamlit UI<br/>src/app.py"]
    UI -->|Planner| V["🛡️ validate_study_inputs &<br/>parse_topics"]
    V --> S["⚙️ allocate_schedule<br/>O(H) Round-Robin"]
    S --> CSV[("💾 study_plans.csv<br/>save & load_recent_plans")]
    S -.->|Optional Tips| AI["🤖 Local Qwen 2.5<br/>via Ollama"]
    UI -->|Study Chat| AI
```

---

## ✨ Key Features

- **🗓️ Deterministic $O(H)$ Scheduler (`allocate_schedule`)** — Maps each 1-hour block `i` to `topics[i % len(topics)]` across up to `1,440` hours (`24 × 60`), bounding topic load skew to **≤ 1 hour**.
- **🧹 Smart Topic Parser (`parse_topics`)** — Accepts comma-, semicolon-, or newline-separated topics and deduplicates case-insensitively in $O(k)$ time while preserving order.
- **🛡️ Domain Guards (`validate_study_inputs`)** — Enforces `1 ≤ hours_per_day ≤ 24`, `1 ≤ days ≤ 60`, and non-empty topics with clear `ValueError` feedback.
- **📊 Topic-Hour Summary (`summarize_topic_hours`)** — Computes exact per-subject hour totals in a clean dictionary.
- **💾 CSV Persistence & Export (`save_plan_to_csv`, `load_recent_plans`)** — Saves timestamped schedules to `study_plans.csv`, displays the 5 most recent plans newest-first, and includes a one-click CSV download button.
- **💬 Multi-Turn Study Chat** — Powered by local `qwen2.5` via Ollama with `st.session_state` history and defensive `try/except` error handling.

---

## 🗂️ Repository Map

```text
personal-study-ai-planner-by-code-plan-/
├── src/
│   ├── app.py                                      # Main Milestone 2 Streamlit interface
│   ├── studyhub_core.py                            # Pure-Python scheduler, validation & CSV I/O
│   └── original_app_reference.py                   # Preserved Milestone 1 prototype
├── tests/
│   └── test_studyhub_core.py                       # 9 automated unittest cases
├── study_plans.csv                                 # Persisted study plan history
├── requirements.txt                                # streamlit & ollama
├── Lazy_and_Study_Hub_Milestone_2_Presentation.pptx
├── Lazy_and_Study_Hub_Milestone_2_Report.docx
└── README.md
```

---

## ⚡ Quick Start

### 1. Clone & Install
```bash
git clone [https://github.com/star-light-bit/personal-study-ai-planner-by-code-plan-.git](https://github.com/star-light-bit/personal-study-ai-planner-by-code-plan-.git)
cd personal-study-ai-planner-by-code-plan-

python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Start Local Ollama *(Optional — for Study Chat & AI Tips)*
```bash
ollama pull qwen2.5
ollama serve
```
> 💡 **Works Offline:** The Python Study Planner, validation, and `study_plans.csv` history run cleanly even when Ollama is offline.

### 3. Launch the App
```bash
streamlit run src/app.py
```

### 4. Run Automated Tests (`9/9`)
```bash
python3 -m unittest discover -s tests -v
```

<details>
<summary>🧪 View all 9 verified unit test cases</summary>

| # | Test Case | Expected Behavior | Status |
| :---: | :--- | :--- | :---: |
| 1 | `3 × 7` normal calculation | Returns `21` total hours | ✅ PASS |
| 2 | `24 × 60` boundary calculation | Returns `1,440` total hours | ✅ PASS |
| 3 | Mixed delimiters + duplicate topic | Case-insensitive dedup, order preserved | ✅ PASS |
| 4 | Empty topic list | Raises `ValueError` | ✅ PASS |
| 5 | `25` hours/day (out of range) | Raises `ValueError` | ✅ PASS |
| 6 | `3` topics, `21` blocks | `21` sessions, `7` blocks per topic | ✅ PASS |
| 7 | `1` topic, `4` blocks | All `4` blocks assigned to single topic | ✅ PASS |
| 8 | Save plan to temporary CSV | Writes header + 1 plan record | ✅ PASS |
| 9 | Read recent CSV history | Returns newest record first | ✅ PASS |

</details>

---

## 👥 Team & Roles

| Team Member | Enrollment No. | Batch / Sec | Role & Contribution |
| :--- | :--- | :--- | :--- |
| **Sheikh Raed Salah** | `S26CSEU2428` | `Batch 68 / S34` | 🏗️ **Project Lead** — Directed architecture, evaluated feasibility, co-developed core Python code, and led technical review. |
| **Tanush Saluja** | `S26CSEU2319` | `Batch 66 / S33` | 💻 **Co-Developer** — Collaborated on research, modular structure, code refinement, and final submission review. |
| **Akhilesh Kumar Kushwaha** | `S26CSEU2427` | `Batch 68 / S3` | 📝 **Report & Presentation Lead** — Authored the Milestone 2 report, 9-slide deck, and packaged the final submission. • [GitHub Portfolio]([Add Your GitHub Portfolio URL]) |

---

*Built with 🐍 Python, 🎈 Streamlit, and 🤖 Ollama (`qwen2.5`) • Bennett University (`2026CSAE100`, AY 2026–27)*
