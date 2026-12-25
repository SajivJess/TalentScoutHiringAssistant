# Contributing to TalentScout Hiring Assistant & Constructure AI Modules

Thank you for contributing! Please follow these guidelines to keep the screening assistant and backend extraction modules secure, clean, and easy to run.

## Local Development Setup

1. Fork and clone the repository:
   ```bash
   git clone https://github.com/SajivJess/TalentScoutHiringAssistant.git
   cd TalentScoutHiringAssistant
   ```
2. Create a Python 3.8+ virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   # Windows PowerShell: .\.venv\Scripts\Activate.ps1
   # Linux / macOS:      source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` (and optionally `backend/.env.example` to `backend/.env`) and add your `GEMINI_API_KEY`.

## Verification Checks

Run compilation and unit/UI checks before opening a pull request:

```bash
python -m compileall -q .
python -c "import streamlit_app; from backend import rag_pipeline_simple, structured_extractor_simple; print('OK')"
streamlit run streamlit_app.py
```

## Pull Request Checklist

- Never commit `.env`, `backend/.env`, `candidate_data/`, uploaded PDFs, or API keys.
- Never log raw API keys or partial key prefixes in log messages.
- Keep `streamlit_app.py` runnable with a graceful offline fallback when `GEMINI_API_KEY` is unset.
- Document any new environment variables in `.env.example` / `backend/.env.example` and `README.md`.
