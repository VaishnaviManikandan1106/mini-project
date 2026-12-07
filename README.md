# NGO Donation Insight & Thank-You Writer (AI-41)

## Problem
NGO teams need to review donation trends and prepare donor acknowledgements efficiently.

## Dataset
`data/donations.csv` contains 120 synthetic donation records. It is generated for demonstration and contains masked donor IDs only.

## Features
- CSV upload, validation and preview
- Pandas calculations: total donations, campaign/month totals, repeat-donor rate and average gift
- Campaign and monthly charts
- Groq-generated personalized thank-you letter and board summary
- Exact amount and campaign inserted by Python
- Letter downloads

## Run locally
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. In the terminal run `python -m venv .venv`
4. Activate: Windows PowerShell `.venv\\Scripts\\Activate.ps1`
5. Run `pip install -r requirements.txt`
6. Copy `.env.example` to `.env` and replace the placeholder with your Groq API key.
7. Run `streamlit run app.py`

## API key
Get a Groq API key from the Groq console. Store it only in `.env` locally or Streamlit Community Cloud app Secrets. Never commit `.env` or share the key.

## AI workflow
Pandas calculates all statistics. Only a minimal donor record and campaign context are used for letter generation. Python inserts the exact CSV amount and campaign into the final letter. AI output containing digits is rejected.

## Prompts
See `prompts/thank_you.txt` and `prompts/board_summary.txt`.

## Model
`llama-3.3-70b-versatile` through Groq API (model availability may change; use a currently available Groq model if needed).

## Testing
See `test-log.md`. Run and update each test with actual pass/fail results.

## Responsible AI
- Uses masked donor IDs
- Synthetic data only
- Does not promise impact figures
- Checks generated letter for numeric claims
- API key is not stored in source code

## Live app
Add your deployed Streamlit Community Cloud URL here after deployment.
