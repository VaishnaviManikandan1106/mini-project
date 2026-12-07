# mini-project
# NGO Donation Insight & Thank-You Writer (AI-41)

## 1. Project Goal
A Generative AI application that analyzes NGO donation records and generates fundraising insights and personalized donor thank-you letters.

**Users:** NGO staff, fundraising teams and administrators.

**Input:** Donation CSV file.

**Output:**
- Total and average donations.
- Repeat donor rate.
- Campaign-wise donation totals.
- Monthly donation trends.
- AI-generated thank-you letters.
- Monthly fundraising summary.
- Downloadable reports.



https://github.com/user-attachments/assets/4cbdd694-00ae-4829-b38a-2abc4f7e6f28


## 2. Dataset Design
- **Source:** Synthetic dataset.
- **Size:** 120 records.
- **File:** donations.csv.

**Columns:** donation_id, donor_ref, campaign, amount, donated_on, donor_type, first_time.

**Campaigns:** Relief, Clean Water, Food Support, Education and Health.

**Processing:** Pandas DataFrame.

## 3. System Architecture and Data Flow
1. Upload donation CSV.
2. Streamlit displays the data.
3. Pandas validates and cleans records.
4. Python calculates donation statistics.
5. Streamlit displays charts and insights.
6. Groq AI generates thank-you letters and board summaries.
7. Python validates the output.
8. Users download reports.



<img width="1159" height="1358" alt="NGO Donation Insight Flowchart" src="https://github.com/user-attachments/assets/c0827d4e-38ae-49ba-b85a-37d5f6ace7fb" />


## 4. Step-by-Step Data Flow
CSV Upload → Streamlit → Pandas Validation → Data Cleaning → Donation Calculations → Groq AI → Python Validation → Dashboard → Download Reports.

## 5. Components and Tools

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Programming | Python |
| Data Processing | Pandas |
| AI API | Groq |
| AI Model | Llama 3.3 70B Versatile |
| Environment | python-dotenv |
| Visualization | Streamlit Charts |
| Storage | CSV |
| Deployment | Streamlit Cloud |
| Version Control | GitHub |

## 6. AI Versus Python Responsibilities

**Python / Pandas:**
- Validate CSV.
- Calculate donation statistics.
- Generate campaign and monthly totals.
- Insert exact donation amounts.
- Validate AI output.

**Groq AI:**
- Generate thank-you letters.
- Create fundraising summaries.
- Generate natural-language content.
- Adapt letter tone.

Python handles calculations, while AI handles text generation.

## 7. Data Structures

The dataset is stored in a Pandas DataFrame.

**Example:**
```python
{
    "donation_id": "DN-0001",
    "donor_ref": "D-049",
    "campaign": "Relief",
    "amount": 1000,
    "donated_on": "2025-03-27",
    "donor_type": "Corporate",
    "first_time": "No"
}
```

**Calculated Data:** Total donations, average donations, repeat donor rate, campaign totals and monthly totals.

## 8. Error Handling
- Empty CSV: Display error.
- Missing columns: Show missing names.
- Invalid amount/date: Remove invalid records.
- Missing API key: Request configuration.
- API failure: Display error.
- Invalid AI output: Reject unsupported numeric claims.
- No valid records: Display error message.

## 9. Security and Privacy
- Store API keys in `.env`.
- Never upload `.env` to GitHub.
- Use Streamlit Secrets for deployment.
- Use masked donor IDs.
- Avoid sharing confidential donor details.
- Send only necessary information to Groq.
- Validate financial information using Python.

## 10. Customized Design Choices and Trade-offs

| Design | Reason |
|---|---|
| Streamlit | Easy dashboard development |
| CSV | Simple data storage |
| Pandas | Accurate calculations |
| Groq API | AI text generation |
| Python calculations | Financial accuracy |
| Masked donor IDs | Privacy protection |
| Streamlit Charts | Simple visualization |
| TXT/CSV downloads | Easy sharing |

## 11. Architecture Diagram

<img width="840" height="1952" alt="mermaid-diagram" src="https://github.com/user-attachments/assets/5b85fb9c-d90f-4538-82d4-6c027e96ef78" />


```text
CSV Upload
    ↓
Data Processing
    ↓
Pandas Validation
    ↓
Donation Calculations
    ↓
Groq AI Analysis
    ↓
Python Validation
    ↓
Dashboard
    ↓
Download Reports
```

## 12. Build Order and Estimated Time

| Task | Time |
|---|---|
| Project setup | 15 min |
| Prepare CSV | 20 min |
| Streamlit interface | 30 min |
| Data validation | 30 min |
| Donation calculations | 25 min |
| Charts | 20 min |
| Groq API connection | 25 min |
| Thank-you letter generation | 30 min |
| Board summary | 20 min |
| Download functionality | 15 min |
| Testing | 30 min |

**Total: 4 hours 20 minutes.**

## 13. Project Folder Structure

```text
ngo_donation_insight_project/
│
├── app.py
├── requirements.txt
├── README.md
├── test-log.md
├── .env
├── .env.example
│
├── data/
│   └── donations.csv
│
└── prompts/
    ├── thank_you.txt
    └── board_summary.txt
```

Note: Never upload `.env` to GitHub.

## 14. Deployment
**Platform:** Streamlit Community Cloud.

1. Upload project to GitHub.
2. Connect GitHub repository to Streamlit Cloud.
3. Select `app.py`.
4. Add Groq API key in Streamlit Secrets.
5. Deploy the application.
6. Test all features.

## 15. Upload Project to GitHub
1. Create a GitHub repository.
2. Open project in VS Code.
3. Initialize Git.
4. Add and commit files.
5. Push files to GitHub.
6. Verify repository contents.

## 16. Connect GitHub to Streamlit Cloud
1. Open Streamlit Community Cloud.
2. Select New App.
3. Connect GitHub.
4. Select the project repository.
5. Choose the main branch.
6. Select `app.py`.
7. Deploy.

## 17. Add Groq API Key
1. Open Groq Developer Console.
2. Generate an API key.
3. Add it to local `.env`:

```text
GROQ_API_KEY=your_groq_api_key
```

4. For deployment, add the key to Streamlit Secrets.

Never expose the API key publicly.

## 18. Deploy and Test
Verify the following:
- CSV upload works.
- Data validation works.
- Donation calculations are correct.
- Charts display properly.
- AI thank-you letters generate.
- Board summaries generate.
- Exact donation amounts are displayed.
- Downloads work.
- API errors are handled.
- Donor privacy is protected.

**Final Outcome:**

The application helps NGOs analyze donation trends, monitor fundraising performance and generate personalized donor thank-you letters using Python, Pandas, Streamlit and Generative AI.
