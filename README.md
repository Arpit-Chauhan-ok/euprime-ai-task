
# Euprime AI Intern Evaluation — Intelligence web Agent

## What this is
A web agent that **identifies, enriches, ranks, and displays high‑probability BD leads**

## How to run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Architecture
Identification → Enrichment → Probability Engine → Dashboard (CSV export)

euprime_ai_task/
├── app.py
├── connectors.py
├── scoring.py
├── requirements.txt
└── README.md


## What reviewers can test
• Filters (location, title, probability)  
• Ranking logic  
• Export to CSV  
• Clear extensibility to real APIs