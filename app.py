import os, re
from io import BytesIO
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
st.set_page_config(page_title="NGO Donation Insight", page_icon="💛", layout="wide")
st.title("💛 NGO Donation Insight & Thank-You Writer")
st.caption("Donation analytics and safe, personalized donor communication")

REQUIRED = ["donation_id", "donor_ref", "campaign", "amount", "donated_on", "donor_type", "first_time"]
uploaded = st.sidebar.file_uploader("Upload donations CSV", type=["csv"])
source = uploaded if uploaded is not None else "data/donations.csv"

@st.cache_data
def load_data(file):
    return pd.read_csv(file)

try:
    df = load_data(source)
except Exception as e:
    st.error(f"Could not read CSV: {e}")
    st.stop()

if df.empty:
    st.error("The CSV is empty. Please upload donation records.")
    st.stop()

missing = [c for c in REQUIRED if c not in df.columns]
if missing:
    st.error("Missing required columns: " + ", ".join(missing))
    st.stop()

df = df.copy()
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df["donated_on"] = pd.to_datetime(df["donated_on"], errors="coerce")
df = df.dropna(subset=["amount", "donated_on"])
df["campaign"] = df["campaign"].fillna("Unspecified").astype(str)
df["donor_ref"] = df["donor_ref"].fillna("Unknown").astype(str)
df["month"] = df["donated_on"].dt.to_period("M").astype(str)
if df.empty:
    st.error("No valid donation rows found. Check amount and donated_on values.")
    st.stop()

st.subheader("Donation data preview")
st.dataframe(df[REQUIRED].head(20), use_container_width=True)

total = df["amount"].sum()
average = df["amount"].mean()
repeat_rate = (df.loc[df["first_time"].astype(str).str.lower().eq("no"), "donor_ref"].nunique()
               / max(df["donor_ref"].nunique(), 1)) * 100
a,b,c = st.columns(3)
a.metric("Total donations", f"₹{total:,.0f}")
b.metric("Average gift", f"₹{average:,.0f}")
c.metric("Repeat donor rate", f"{repeat_rate:.1f}%")

left,right = st.columns(2)
campaign_totals = df.groupby("campaign", dropna=False)["amount"].sum().sort_values(ascending=False)
monthly_totals = df.groupby("month")["amount"].sum().sort_index()
left.subheader("Donations by campaign")
left.bar_chart(campaign_totals)
right.subheader("Donations by month")
right.line_chart(monthly_totals)

st.subheader("AI thank-you letter")
donor_options = df["donor_ref"].drop_duplicates().sort_values().tolist()
selected_donor = st.selectbox("Choose masked donor ID", donor_options)
donor_rows = df[df["donor_ref"] == selected_donor].sort_values("donated_on", ascending=False)
chosen_idx = st.selectbox("Choose donation", donor_rows.index.tolist(),
    format_func=lambda idx: f"{donor_rows.loc[idx, 'campaign']} — ₹{donor_rows.loc[idx, 'amount']:,.0f} — {donor_rows.loc[idx, 'donated_on'].date()}")
record = df.loc[chosen_idx]
amount = float(record["amount"])
campaign = str(record["campaign"])
first_time = str(record["first_time"]).strip().lower() == "yes"
tone = "welcoming and appreciative for a first-time donor" if first_time else "warm and relationship-focused for a returning donor"


def get_client():
    key = os.getenv("GROQ_API_KEY", "")

    try:
        key = st.secrets.get("GROQ_API_KEY", key)
    except Exception:
        pass

    if not key:
        return None

    return Groq(api_key=key)


def ask_groq(system_prompt, user_prompt):
    client = get_client()
    if client is None:
        raise ValueError("Groq API key missing. Add GROQ_API_KEY to .env or Streamlit app Secrets.")
    
    response = client.chat.completions.create(
    model="openai/gpt-oss-120b",

        messages=[{"role":"system","content":system_prompt},{"role":"user","content":user_prompt}],
        temperature=0.3,
        max_tokens=450
    )
    return response.choices[0].message.content.strip()

if st.button("Generate thank-you letter", type="primary"):
    with st.spinner("Writing letter..."):
        try:
            prompt = open("prompts/thank_you.txt", encoding="utf-8").read()
            # Only masked ID and campaign context are sent; amount/campaign are inserted by Python.
            ai_text = ask_groq(prompt, f"Donor type: {record['donor_type']}. Tone: {tone}. Campaign: {campaign}. Write a short letter body without any digits or numeric claims. Do not repeat the campaign name or donation amount.")
            if re.search(r"\d", ai_text):
                st.error("AI output contained a number and was rejected. Please try again.")
            else:
                letter = (f"Dear {selected_donor},\n\nThank you for your donation of ₹{amount:,.0f} "
                          f"toward our {campaign} campaign.\n\n{ai_text}\n\n"
                          "Your support is sincerely appreciated.\n\nWith gratitude,\nNGO Team")
                st.session_state["letter"] = letter
                st.session_state["letter_csv"] = pd.DataFrame([{
                    "donor_ref": selected_donor, "donation_id": record["donation_id"],
                    "campaign": campaign, "amount": amount, "thank_you_letter": letter
                }])
        except Exception as e:
            st.error(f"Could not generate letter: {e}")

if "letter" in st.session_state:
    st.text_area("Letter preview", st.session_state["letter"], height=260)
    st.download_button("Download letter (.txt)", st.session_state["letter"],
                       file_name=f"thank_you_{selected_donor}.txt", mime="text/plain")
    csv_bytes = st.session_state["letter_csv"].to_csv(index=False).encode("utf-8")
    st.download_button("Download generated letter (.csv)", csv_bytes,
                       file_name="generated_thank_you_letters.csv", mime="text/csv")

st.subheader("Monthly fundraising summary for board")
if st.button("Generate board summary"):
    monthly = monthly_totals.reset_index()
    monthly.columns = ["month", "donation_total"]
    monthly_text = monthly.to_string(index=False)
    try:
        board_prompt = open("prompts/board_summary.txt", encoding="utf-8").read()
        summary = ask_groq(board_prompt, "Summarize these Pandas-computed monthly totals. Do not add unsupported impact claims:\n" + monthly_text)
        st.write(summary)
    except Exception as e:
        st.error(f"Could not generate summary: {e}")

st.caption("Synthetic sample data. Do not upload real personal or confidential donor information.")
