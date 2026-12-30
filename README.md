# AI First Call (Stage 1)
Small Python script using `google-genai` to classify listings as `SPAM` or `SAFE` with multi-model fallback.

## Setup
1. Create a virtual environment and install dependencies:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install google-genai python-dotenv