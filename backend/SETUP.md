# Environment Setup Instructions

## 1. Create a Google Gemini API Key

1. Open [Google AI Studio](https://aistudio.google.com/apikey).
2. Create an API key (starts with `AIza...`).

## 2. Configure Local `.env` Files

Copy the root template and add your key:

```bash
cp .env.example .env
# Optional: also copy backend/.env.example to backend/.env when running backend modules standalone
cp backend/.env.example backend/.env
```

Set `GEMINI_API_KEY` inside `.env` (never commit `.env` or hardcode keys in source files — both root `.env` and `backend/.env` are excluded via `.gitignore`).

## 3. Cloud / Container Deployment Secrets

When deploying to Streamlit Community Cloud, Hugging Face Spaces, or Docker:
- Add `GEMINI_API_KEY` in the platform's **Secrets / Environment Variables** panel instead of committing keys to the repository.
- Optionally override `GEMINI_MODEL` (defaults to `gemini-2.5-flash`).
