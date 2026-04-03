import pandas as pd
import numpy as np
import random

random.seed(42)
np.random.seed(42)

# ── Respondent pools ──────────────────────────────────────────────────────

age_groups   = ["18-24", "25-34", "35-44", "45-54", "55+"]
regions      = ["Northeast", "Midwest", "South", "West"]
product_lines = ["Basic", "Standard", "Premium"]
industries   = ["Healthcare", "Finance", "Retail"]
genders      = ["Male", "Female", "Non-binary / Prefer not to say"]

# ── Realistic open-ended feedback by NPS group ───────────────────────────

promoter_feedback = [
    "Excellent product quality, highly recommend to anyone looking for reliability.",
    "Outstanding customer service — the team was responsive and resolved everything quickly.",
    "Best product in this category. Exceeded my expectations in every way.",
    "Fantastic experience from onboarding to ongoing support. Will definitely recommend.",
    "Great value for the price. Consistent quality and very easy to use.",
    "Incredibly smooth experience. The product works exactly as advertised.",
    "The support team is amazing. Any issue was resolved within the same day.",
    "Very impressed with the product performance. Highly satisfied overall.",
    "Seamless experience throughout. Would recommend to colleagues without hesitation.",
    "Exceptional service quality. The team went above and beyond every time.",
    "Product reliability is outstanding. Zero issues after months of use.",
    "Highly intuitive and easy to use. Our team adopted it with no friction at all.",
    "Brilliant product backed by a genuinely helpful support team.",
    "Consistently delivers on its promises. Very happy with the overall experience.",
    "Impressed by how quickly new features are rolled out. Keeps getting better.",
]

passive_feedback = [
    "Product is decent and does what it needs to, but nothing remarkable.",
    "Works fine for our needs. A few minor improvements would make it excellent.",
    "Okay experience overall. Customer service could be faster.",
    "Meets basic requirements but lacks some advanced features we expected.",
    "Average experience — the product is good but onboarding was slow.",
    "Functional and reliable, though the interface could be more intuitive.",
    "Support is helpful but response times could be improved.",
    "Generally satisfied, but there are occasional bugs that need attention.",
    "Does the job well enough. Not exceptional but not disappointing either.",
    "Solid product with room for improvement in reporting and analytics features.",
    "Works as expected. Would like to see better integration options in the future.",
    "Mostly positive experience, but pricing could be more competitive.",
    "Good product overall. The mobile experience needs more work though.",
    "Reasonable quality for the price. Setup took longer than expected.",
    "Adequate for current needs but we may explore alternatives as we scale.",
]

detractor_feedback = [
    "Product quality is disappointing. Not worth the price we are paying.",
    "Customer support is slow and unhelpful. Issues take too long to resolve.",
    "Too many bugs and technical issues. Very frustrating to use on a daily basis.",
    "Not satisfied with the overall experience. Expected much better for the cost.",
    "Terrible onboarding experience. We were left with very little guidance.",
    "The product crashes frequently and support has not addressed the root cause.",
    "Very disappointed. The product does not deliver on what was promised.",
    "Poor communication from the team. We are left waiting on critical updates.",
    "Pricing increased with no improvement in product or service quality.",
    "Not reliable enough for our business needs. Exploring other options now.",
    "The interface is confusing and support documentation is outdated.",
    "Multiple unresolved issues over several months. Very poor responsiveness.",
    "Not what we expected based on the sales pitch. Feels like bait and switch.",
    "Significant downtime issues have impacted our operations multiple times.",
    "Would not recommend. The product lacks key features competitors already offer.",
]

# ── NPS score distribution (realistic: NPS ~18) ───────────────────────────
# Promoters 9-10: 42%, Passives 7-8: 34%, Detractors 0-6: 24%

def generate_nps_score():
    r = random.random()
    if r < 0.42:
        return random.choice([9, 9, 9, 10, 10])
    elif r < 0.76:
        return random.choice([7, 7, 8, 8])
    else:
        return random.choice([0, 1, 2, 3, 4, 5, 5, 6, 6])

def get_feedback(nps):
    if nps >= 9:
        return random.choice(promoter_feedback)
    elif nps >= 7:
        return random.choice(passive_feedback)
    else:
        return random.choice(detractor_feedback)

def get_satisfaction(nps):
    if nps >= 9:   return random.choice([4, 4, 5, 5, 5])
    elif nps >= 7: return random.choice([3, 3, 4, 4])
    else:          return random.choice([1, 1, 2, 2, 3])

def get_support(nps):
    if nps >= 9:   return random.choice([4, 4, 5, 5])
    elif nps >= 7: return random.choice([3, 3, 4])
    else:          return random.choice([1, 1, 2, 3])

def get_ease(nps):
    if nps >= 9:   return random.choice([4, 5, 5])
    elif nps >= 7: return random.choice([3, 4, 4])
    else:          return random.choice([1, 2, 2, 3])

# ── Build dataset ─────────────────────────────────────────────────────────

rows = []
for i in range(1, 501):
    nps = generate_nps_score()
    rows.append({
        "respondent_id":        f"R{str(i).zfill(4)}",
        "age_group":            np.random.choice(age_groups,   p=[0.12, 0.28, 0.26, 0.20, 0.14]),
        "gender":               np.random.choice(genders,      p=[0.46, 0.48, 0.06]),
        "region":               np.random.choice(regions,      p=[0.25, 0.22, 0.30, 0.23]),
        "industry":             np.random.choice(industries,   p=[0.35, 0.38, 0.27]),
        "product_line":         np.random.choice(product_lines,p=[0.30, 0.42, 0.28]),
        "nps_score":            nps,
        "satisfaction_rating":  get_satisfaction(nps),
        "ease_of_use_rating":   get_ease(nps),
        "support_rating":       get_support(nps),
        "would_purchase_again": "Yes" if nps >= 7 else random.choice(["Yes", "No", "No", "No"]),
        "open_ended_feedback":  get_feedback(nps),
    })

df = pd.DataFrame(rows)
df.to_csv("/home/claude/consumer-nps-survey-analysis/data/nps_survey_data.csv", index=False)
print(f"Dataset generated: {len(df)} rows")
print(df["nps_score"].value_counts().sort_index())
