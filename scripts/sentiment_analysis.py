"""
Consumer NPS & Sentiment Analysis
Author: Alisha Sharma
GitHub: https://github.com/asharma0600/consumer-nps-survey-analysis

Analyzes a 500-respondent NPS survey (Qualtrics-style export) to:
  1. Calculate overall NPS and segment-level NPS
  2. Score open-ended feedback sentiment using VADER
  3. Identify key themes driving promoter and detractor responses
  4. Export a clean analysis CSV for Excel reporting
"""

import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# ── 1. Load data ──────────────────────────────────────────────────────────

df = pd.read_csv("data/nps_survey_data.csv")
print(f"Loaded {len(df)} survey responses\n")

# ── 2. Classify NPS groups ────────────────────────────────────────────────

def classify_nps(score):
    if score >= 9:  return "Promoter"
    elif score >= 7: return "Passive"
    else:            return "Detractor"

df["nps_group"] = df["nps_score"].apply(classify_nps)

# ── 3. Calculate overall NPS ──────────────────────────────────────────────

total       = len(df)
promoters   = len(df[df["nps_group"] == "Promoter"])
detractors  = len(df[df["nps_group"] == "Detractor"])
nps_score   = round(((promoters - detractors) / total) * 100, 1)

print("=" * 50)
print("OVERALL NPS RESULTS")
print("=" * 50)
print(f"Total Respondents : {total}")
print(f"Promoters  (9-10) : {promoters}  ({round(promoters/total*100,1)}%)")
print(f"Passives   (7-8)  : {len(df[df['nps_group']=='Passive'])}  ({round(len(df[df['nps_group']=='Passive'])/total*100,1)}%)")
print(f"Detractors (0-6)  : {detractors}  ({round(detractors/total*100,1)}%)")
print(f"\nNet Promoter Score: {nps_score}")
print()

# ── 4. NPS by segment ─────────────────────────────────────────────────────

def calc_nps(group_df):
    t = len(group_df)
    if t == 0: return None
    p = len(group_df[group_df["nps_group"] == "Promoter"])
    d = len(group_df[group_df["nps_group"] == "Detractor"])
    return round(((p - d) / t) * 100, 1)

print("=" * 50)
print("NPS BY INDUSTRY")
print("=" * 50)
for industry in df["industry"].unique():
    subset = df[df["industry"] == industry]
    print(f"  {industry:<12} : NPS {calc_nps(subset):>6}  (n={len(subset)})")

print()
print("=" * 50)
print("NPS BY PRODUCT LINE")
print("=" * 50)
for product in ["Basic", "Standard", "Premium"]:
    subset = df[df["product_line"] == product]
    print(f"  {product:<10} : NPS {calc_nps(subset):>6}  (n={len(subset)})")

print()
print("=" * 50)
print("NPS BY REGION")
print("=" * 50)
for region in df["region"].unique():
    subset = df[df["region"] == region]
    print(f"  {region:<12} : NPS {calc_nps(subset):>6}  (n={len(subset)})")

print()
print("=" * 50)
print("NPS BY AGE GROUP")
print("=" * 50)
for age in ["18-24", "25-34", "35-44", "45-54", "55+"]:
    subset = df[df["age_group"] == age]
    print(f"  {age:<8} : NPS {calc_nps(subset):>6}  (n={len(subset)})")

# ── 5. VADER Sentiment Scoring ────────────────────────────────────────────

print()
print("=" * 50)
print("RUNNING VADER SENTIMENT ANALYSIS...")
print("=" * 50)

analyzer = SentimentIntensityAnalyzer()

def get_sentiment_score(text):
    return analyzer.polarity_scores(str(text))["compound"]

def classify_sentiment(score):
    if score >= 0.05:   return "Positive"
    elif score <= -0.05: return "Negative"
    else:                return "Neutral"

df["sentiment_score"]    = df["open_ended_feedback"].apply(get_sentiment_score)
df["sentiment_category"] = df["sentiment_score"].apply(classify_sentiment)

print(f"Sentiment scoring complete for {len(df)} responses")
print()

# ── 6. Sentiment breakdown by NPS group ───────────────────────────────────

print("=" * 50)
print("SENTIMENT DISTRIBUTION BY NPS GROUP")
print("=" * 50)
for group in ["Promoter", "Passive", "Detractor"]:
    subset = df[df["nps_group"] == group]
    pos = len(subset[subset["sentiment_category"] == "Positive"])
    neg = len(subset[subset["sentiment_category"] == "Negative"])
    neu = len(subset[subset["sentiment_category"] == "Neutral"])
    avg = round(subset["sentiment_score"].mean(), 3)
    print(f"\n  {group} (n={len(subset)})")
    print(f"    Positive : {pos} ({round(pos/len(subset)*100,1)}%)")
    print(f"    Neutral  : {neu} ({round(neu/len(subset)*100,1)}%)")
    print(f"    Negative : {neg} ({round(neg/len(subset)*100,1)}%)")
    print(f"    Avg Sentiment Score : {avg}")

# ── 7. Key insight: Detractor sentiment by industry ───────────────────────

print()
print("=" * 50)
print("DETRACTOR SENTIMENT BY INDUSTRY")
print("(Where are negative experiences concentrated?)")
print("=" * 50)
detractors_df = df[df["nps_group"] == "Detractor"]
for industry in df["industry"].unique():
    subset = detractors_df[detractors_df["industry"] == industry]
    if len(subset) > 0:
        neg_pct = round(len(subset[subset["sentiment_category"]=="Negative"])/len(subset)*100,1)
        avg_sat  = round(df[df["industry"]==industry]["satisfaction_rating"].mean(), 2)
        print(f"  {industry:<12} : {neg_pct}% negative feedback | Avg satisfaction: {avg_sat}/5")

# ── 8. Average ratings by segment ─────────────────────────────────────────

print()
print("=" * 50)
print("AVERAGE RATINGS BY PRODUCT LINE")
print("=" * 50)
rating_cols = ["satisfaction_rating", "ease_of_use_rating", "support_rating"]
seg = df.groupby("product_line")[rating_cols].mean().round(2)
print(seg.to_string())

# ── 9. Export analysis output ─────────────────────────────────────────────

output_cols = [
    "respondent_id", "age_group", "gender", "region", "industry",
    "product_line", "nps_score", "nps_group", "satisfaction_rating",
    "ease_of_use_rating", "support_rating", "would_purchase_again",
    "open_ended_feedback", "sentiment_score", "sentiment_category"
]

df[output_cols].to_csv("data/nps_analysis_output.csv", index=False)
print()
print("=" * 50)
print("OUTPUT SAVED: data/nps_analysis_output.csv")
print("=" * 50)
