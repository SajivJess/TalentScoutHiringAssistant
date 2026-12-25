# TalentScout Hiring Assistant & Constructure AI Modules

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-2.5%20Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](LICENSE)

**An AI-powered candidate intake & technical screening assistant (`streamlit_app.py`) paired with modular Gemini RAG and structured construction-schedule extraction utilities (`backend/`).**

</div>

---

## Table of Contents

- [Purpose & What Problem Does It Solve?](#purpose--what-problem-does-it-solve)
- [Innovation & Key Highlights](#innovation--key-highlights)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Prerequisites & Step-by-Step Installation](#prerequisites--step-by-step-installation)
- [Step-by-Step How to Use](#step-by-step-how-to-use)
- [Environment Variables](#environment-variables)
- [Project Structure](#project-structure)
- [Contributing & License](#contributing--license)

---

## Purpose & What Problem Does It Solve?

Early-stage technical hiring involves repetitive screening calls to collect basic candidate logistics (experience, location, target role, tech stack) and calibrate relevant assessment questions before an engineering interview. Meanwhile, document-heavy workflows (such as reviewing construction specification PDFs for door, room, and MEP equipment schedules) require converting unstructured pages into structured JSON records with page citations.

This repository solves both workflows with Google Gemini (`gemini-2.5-flash` default):
- **TalentScout Hiring Assistant (`streamlit_app.py`)**: Conducts a deterministic, validated multi-stage screening chat, categorizes declared skills across 6 technology domains, generates experience-calibrated technical questions, exports downloadable candidate summaries, and stores local session records in gitignored JSON.
- **Constructure AI Backend Modules (`backend/`)**: Provides reusable `RAGPipeline` (multi-turn Q&A with confidence scoring and page citations) and `StructuredExtractor` (JSON extraction for door schedules, room schedules, and MEP equipment lists).

---

## Innovation & Key Highlights

- **Deterministic 10-Stage Screening State Machine (`ConversationState`)**: Progresses strictly through `greeting` → `name` → `email` → `phone` → `experience` → `position` → `location` → `tech_stack` → `questions` → `completed` so mandatory screening inputs are always validated and captured cleanly.
- **Word-Boundary Tech Stack Classification & Fit Scoring (`analyze_tech_stack`, `calculate_match_score`)**: Categorizes candidate skills into `languages`, `frontend`, `backend`, `databases`, `cloud`, and `ml_ai` without substring collisions, assigns Junior / Mid-Level / Senior tiers, and computes a skill breadth percentage.
- **Graceful Fallback Without Crashing**: When `GEMINI_API_KEY` is missing or an API call is blocked/unavailable, `streamlit_app.py` switches to an offline fallback message while keeping intake and scoring operational, and `RAGPipeline` returns formatted context chunks with source citations.
- **Schema-Guided Schedule Extraction (`StructuredExtractor`)**: Auto-detects `door schedule`, `room`, and `equipment` queries and extracts structured JSON arrays alongside document filenames and page numbers.

---

## Features

### TalentScout Hiring Assistant (`streamlit_app.py`)
- **Conversational Intake UI**: Streamlit chat interface with sidebar progress bar, step counter (`Step X of 8`), and session metrics (`Messages`, `Fields Collected`).
- **Inline Input Validation**: Regex/bounds validators for email (`validate_email`), international phone format (`validate_phone`), and `0–50` years of experience (`validate_experience`).
- **Tailored Technical Assessment**: Generates 3 practical technical questions matched to the candidate's experience and tech stack.
- **Candidate Persistence & Admin View**: Saves timestamped profiles (`CAND_YYYYMMDD_HHMMSS`) to `CANDIDATE_DATA_PATH` (`candidate_data/candidates.json`), generates `.txt` summary downloads, and displays the latest submissions in an admin dashboard panel.

### Construction Document Modules (`backend/`)
- **Async RAG Pipeline (`backend/rag_pipeline_simple.py`)**: Multi-turn `RAGPipeline.process_query()` with relevance-based confidence (`high` / `medium` / `low`) and cited sources.
- **Structured Extractor (`backend/structured_extractor_simple.py`)**: JSON extraction for door marks/dimensions/fire ratings, room finishes/areas/ceiling heights, and MEP equipment tags/capacities/manufacturers.
- **Model Inspector (`list_models.py`)**: Lists available Gemini models supporting `generateContent`.

---

## Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **UI Runtime** | Streamlit (`>=1.28.0`) | Conversational screening UI, progress sidebar, `.txt` download, admin view |
| **LLM SDK** | `google-generativeai` (`>=0.3.0`, `gemini-2.5-flash`) | Question generation, closing replies, RAG Q&A, and JSON schedule extraction |
| **Configuration** | `python-dotenv` (`>=1.0.0`) | `.env` loading for `GEMINI_API_KEY` and model/storage overrides |
| **Persistence** | Local JSON (`candidate_data/candidates.json`) | Timestamped candidate profile storage (gitignored) |

---

## Prerequisites & Step-by-Step Installation

### Prerequisites
- **Python 3.8+** and `pip`
- **Git**
- *(Optional for live AI responses; fallback mode works without a key)* A Google Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)

### Step 1: Clone the Repository
```bash
git clone https://github.com/SajivJess/TalentScoutHiringAssistant.git
cd TalentScoutHiringAssistant
```

### Step 2: Create & Activate a Virtual Environment
```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# Windows CMD
.venv\Scripts\activate.bat
# macOS / Linux
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
```bash
cp .env.example .env
# Windows PowerShell: Copy-Item .env.example .env
```
Open `.env` and set `GEMINI_API_KEY=your_key_here` (see [`backend/SETUP.md`](backend/SETUP.md) for deployment secret notes).

---

## Step-by-Step How to Use

### 1. Verify Gemini Models (Optional)
```bash
python list_models.py
```

### 2. Launch the TalentScout Hiring Assistant
```bash
streamlit run streamlit_app.py
```
Open `http://localhost:8501` in your browser:
1. Answer the assistant's sequential prompts: **Full Name** → **Email** → **Phone** → **Years of Experience** → **Desired Position** → **Location** → **Tech Stack** (for example: `Python, FastAPI, PostgreSQL, Docker`).
2. Review your automatically categorized **Tech Stack Analysis** and 3 tailored **Technical Questions**.
3. Once completed, click **Download Summary** to export the candidate `.txt` report, **View All Candidates** in the sidebar to inspect saved JSON records, or **Start New Interview** to reset.
4. Type `bye`, `exit`, `quit`, `done`, or `finish` at any stage to end the session gracefully.

### 3. Use the Backend RAG & Structured Extractor Modules in Python
Pass a document processor exposing `search_documents(query, top_k=5, filters=None)` into `RAGPipeline`, or pass retrieved text chunks directly to `StructuredExtractor`:
```python
from backend.structured_extractor_simple import StructuredExtractor

extractor = StructuredExtractor()
chunks = [{"filename": "spec.pdf", "page_number": 4, "content": "Door D-101, Hollow Metal, 900x2100mm, 1 Hour fire rating."}]
result = extractor.extract_structured_data("Extract door schedule", chunks)
print(result)
```

---

## Environment Variables

Configure these in root `.env` (template: [`.env.example`](.env.example)) and optionally in `backend/.env` (template: [`backend/.env.example`](backend/.env.example)):

| Variable | Required | Default | Description |
| :--- | :--- | :--- | :--- |
| `GEMINI_API_KEY` | Recommended (offline fallback if unset) | — | Google Gemini API key (`AIza...`) |
| `GEMINI_MODEL` | Optional | `gemini-2.5-flash` | Gemini model ID for `streamlit_app.py` and `backend/` modules |
| `CANDIDATE_DATA_PATH` | Optional | `candidate_data/candidates.json` | Local JSON file path for saved candidate screening records |
| `SECRET_KEY` | Optional (`backend/.env.example`) | — | Signing secret for optional backend extensions |
| `UPLOAD_DIR` / `CHROMA_DB_DIR` | Optional (`backend/.env.example`) | `./uploads` / `./chroma_db` | Directory paths for optional backend document storage |

---

## Project Structure

```text
TalentScoutHiringAssistant/
├── .env.example                           # Root environment template
├── .gitignore                             # Excludes .env*, candidate_data/, models, *.pdf, logs
├── CONTRIBUTING.md                        # Contribution & testing guide
├── LICENSE                                # MIT License
├── README.md                              # Documentation
├── requirements.txt                       # Python dependencies
├── streamlit_app.py                       # TalentScout Hiring Assistant Streamlit UI
├── list_models.py                         # Gemini model listing utility
└── backend/
    ├── .env.example                       # Backend environment template
    ├── .gitignore                         # Backend ignore rules
    ├── SETUP.md                           # API key & deployment secrets guide
    ├── requirements.txt                   # Backend Python dependencies
    ├── rag_pipeline_simple.py             # Async Gemini RAGPipeline with source citations
    └── structured_extractor_simple.py     # Gemini JSON extractor for door/room/equipment schedules
```

---

## Contributing & License

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

This project is released under the **MIT License** — see [LICENSE](LICENSE) for full terms.
