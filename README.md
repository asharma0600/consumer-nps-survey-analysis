# Consumer NPS & Sentiment Analysis

**Tools:** Python · SQL · Excel · VADER Sentiment Analysis  
**Domain:** Market Research · Consumer Insights · Survey Analytics  
**Dataset:** 500-respondent synthetic survey (Qualtrics-style export)

---

## Project Overview

This project analyzes a 500-respondent NPS (Net Promoter Score) survey to identify customer satisfaction drivers, segment detractor patterns, and surface actionable insights across industry, region, product line, and age group.

The analysis pipeline mirrors real-world market research workflows — from a structured Qualtrics CSV export through Python-based sentiment scoring, SQL segmentation queries, and a formatted Excel insight brief for senior stakeholders.

---

## Business Problem

Companies running quarterly NPS surveys often have hundreds of open-ended responses with no structured way to analyze them at scale. Manually reading 500 feedback entries is time-consuming and inconsistent. This project automates sentiment scoring using VADER, allowing analysts to quickly identify where negative sentiment is concentrated — by product, region, or customer segment — and prioritize action accordingly.

---

## Key Findings

| Metric | Result |
|---|---|
| Overall NPS Score | **18.4** |
| Promoters (9–10) | 213 respondents — 42.6% |
| Passives (7–8) | 166 respondents — 33.2% |
| Detractors (0–6) | 121 respondents — 24.2% |
| Highest NPS by Industry | Healthcare — 24.1 |
| Lowest NPS by Industry | Retail — 7.5 |
| Highest NPS by Region | West — 24.1 |
| Lowest NPS by Region | South — 14.5 |
| Detractor Negative Sentiment | 50.4% of detractor feedback scored negative via VADER |

---

## Project Structure

```
consumer-nps-survey-analysis/
│
├── data/
│   ├── nps_survey_data.csv          # Synthetic Qualtrics-style export (500 respondents)
│   └── nps_analysis_output.csv      # Enriched dataset with NPS group + sentiment scores
│
├── scripts/
│   ├── generate_data.py             # Generates synthetic survey dataset
│   ├── sentiment_analysis.py        # VADER scoring + NPS calculation + segment analysis
│   ├── nps_queries.sql              # SQL queries for segment-level NPS and sentiment analysis
│   └── generate_excel_report.py     # Builds formatted Excel insight brief
│
├── output/
│   └── NPS_Insight_Brief.xlsx       # 3-tab Excel report: Summary · Sentiment · Findings
│
├── requirements.txt
└── README.md
```

---

## Analysis Workflow

```
Qualtrics CSV Export (500 respondents)
          ↓
  Python — sentiment_analysis.py
  • Classify respondents: Promoter / Passive / Detractor
  • Calculate overall NPS and segment-level NPS
  • Run VADER on open-ended feedback → sentiment score + category
  • Export enriched CSV
          ↓
  SQL — nps_queries.sql
  • NPS by industry, product line, region, age group
  • Sentiment distribution by NPS group
  • Detractor negative feedback concentration
  • Purchase intent by segment
          ↓
  Excel — NPS_Insight_Brief.xlsx
  • Tab 1: NPS Summary by segment
  • Tab 2: Sentiment analysis breakdown
  • Tab 3: Key findings and strategic recommendations
```

---

## Dataset Columns

| Column | Description |
|---|---|
| respondent_id | Unique respondent identifier |
| age_group | 18–24 / 25–34 / 35–44 / 45–54 / 55+ |
| gender | Male / Female / Non-binary |
| region | Northeast / Midwest / South / West |
| industry | Healthcare / Finance / Retail |
| product_line | Basic / Standard / Premium |
| nps_score | 0–10 NPS rating |
| nps_group | Promoter / Passive / Detractor |
| satisfaction_rating | 1–5 Likert scale |
| ease_of_use_rating | 1–5 Likert scale |
| support_rating | 1–5 Likert scale |
| would_purchase_again | Yes / No |
| open_ended_feedback | Free-text response |
| sentiment_score | VADER compound score (−1 to +1) |
| sentiment_category | Positive / Neutral / Negative |

---

## How to Run

```bash
# 1. Clone the repository
git clone https://github.com/asharma0600/consumer-nps-survey-analysis.git
cd consumer-nps-survey-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate the synthetic dataset
python scripts/generate_data.py

# 4. Run NPS and sentiment analysis
python scripts/sentiment_analysis.py

# 5. Generate Excel insight brief
python scripts/generate_excel_report.py
```

---

## Strategic Recommendations

1. **Retail vertical needs immediate attention** — NPS of 7.5 is significantly below Healthcare (24.1) and Finance (20.9). Detractor analysis shows support responsiveness as the primary driver.
2. **South region retention gap** — NPS of 14.5 vs West at 24.1 represents a 9.6-point gap. Targeted engagement campaigns recommended.
3. **Age segment 35–44 is underperforming** — Lowest NPS at 12.2. This segment shows higher passive rates, indicating satisfaction that is not converting to advocacy.
4. **Promoter base is strong** — 88.3% positive sentiment among Promoters provides a reliable testimonial and referral program foundation.

---

## Skills Demonstrated

- **Survey Data Analysis** — NPS methodology, Likert scale aggregation, segment benchmarking
- **Python** — pandas for data manipulation, VADER for automated sentiment scoring
- **SQL** — multi-dimensional segmentation queries, aggregation, conditional logic
- **Excel** — formatted stakeholder-ready insight brief with conditional formatting
- **Market Research Methodology** — translating raw survey data into strategic business recommendations

---

*Synthetic dataset generated for portfolio purposes. Modeled after real-world Qualtrics survey exports.*
