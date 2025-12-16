import streamlit as st
import pandas as pd
from connectors import fetch_profiles
from scoring import score_lead

st.set_page_config(page_title="Euprime Lead Intelligence", layout="wide")
st.title("🔬 Lead Intelligence Dashboard — 3D In‑Vitro Models")

data = fetch_profiles()

for lead in data:
    lead['probability'] = score_lead(lead)

df = pd.DataFrame(data).sort_values("probability", ascending=False)
df.insert(0, "rank", range(1, len(df)+1))

# Filters
with st.sidebar:
    st.header("Filters")
    min_score = st.slider("Minimum Probability", 0, 100, 0)

filtered = df[df["probability"] >= min_score]

st.dataframe(filtered, use_container_width=True)

st.download_button(
    "⬇️ Export CSV",
    filtered.to_csv(index=False),
    file_name="euprime_leads.csv"
)
