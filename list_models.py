import os
import sys
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY", "").strip()
if not api_key:
    print("GEMINI_API_KEY not found in environment or .env file.")
    sys.exit(1)

genai.configure(api_key=api_key)

print("\n" + "=" * 60)
print("AVAILABLE GEMINI MODELS")
print("=" * 60)

for m in genai.list_models():
    if "generateContent" in m.supported_generation_methods:
        print(f"\nModel: {m.name}")
        print(f"  Display Name: {m.display_name}")
        desc = (m.description or "")[:100]
        print(f"  Description: {desc}...")
        print(f"  Methods: {', '.join(m.supported_generation_methods)}")

print("\n" + "=" * 60)
print("RECOMMENDATION FOR HIRING ASSISTANT:")
print("=" * 60)
print(
    "\nDefault Model: gemini-2.5-flash\n"
    "- Fast response times for interactive chat screening\n"
    "- Cost-effective for structured JSON extraction & RAG Q&A\n"
)
