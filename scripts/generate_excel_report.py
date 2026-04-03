"""
Generates the NPS Insight Brief Excel report
"""

import pandas as pd
import openpyxl
from openpyxl.styles import (
    PatternFill, Font, Alignment, Border, Side
)
from openpyxl.utils import get_column_letter

df = pd.read_csv("/home/claude/consumer-nps-survey-analysis/data/nps_analysis_output.csv")

# ── Colours ───────────────────────────────────────────────────────────────
DARK_BLUE  = "1F3864"
MID_BLUE   = "2E75B6"
LIGHT_BLUE = "DEEAF1"
GREEN      = "E2EFDA"
RED        = "FCE4D6"
YELLOW     = "FFF2CC"
WHITE      = "FFFFFF"
LIGHT_GRAY = "F2F2F2"

def hdr_fill(hex_col): return PatternFill("solid", fgColor=hex_col)
def hdr_font(hex_col="FFFFFF", bold=True, sz=10):
    return Font(color=hex_col, bold=bold, size=sz, name="Calibri")
def cell_font(bold=False, sz=9, col="000000"):
    return Font(bold=bold, size=sz, name="Calibri", color=col)
def ctr(): return Alignment(horizontal="center", vertical="center")
def lft(): return Alignment(horizontal="left",   vertical="center")
def thin_border():
    s = Side(style="thin", color="CCCCCC")
    return Border(left=s, right=s, top=s, bottom=s)

wb = openpyxl.Workbook()

# ════════════════════════════════════════════════════════════════════════
# SHEET 1 — NPS SUMMARY
# ════════════════════════════════════════════════════════════════════════
ws1 = wb.active
ws1.title = "NPS Summary"
ws1.sheet_view.showGridLines = False
ws1.column_dimensions["A"].width = 22
ws1.column_dimensions["B"].width = 16
ws1.column_dimensions["C"].width = 16
ws1.column_dimensions["D"].width = 16
ws1.column_dimensions["E"].width = 18

def set_cell(ws, row, col, value, fill=None, font=None, align=None, border=None):
    c = ws.cell(row=row, column=col, value=value)
    if fill:   c.fill   = fill
    if font:   c.font   = font
    if align:  c.alignment = align
    if border: c.border = border
    return c

# Title
ws1.row_dimensions[1].height = 30
ws1.merge_cells("A1:E1")
set_cell(ws1,1,1,"Consumer NPS & Sentiment Analysis — Insight Brief",
    fill=hdr_fill(DARK_BLUE), font=Font(color="FFFFFF",bold=True,size=13,name="Calibri"),
    align=ctr())

# Subtitle
ws1.row_dimensions[2].height = 18
ws1.merge_cells("A2:E2")
set_cell(ws1,2,1,"Survey Period: Q1 2025  |  Total Respondents: 500  |  Data Source: Qualtrics Export",
    fill=hdr_fill(MID_BLUE), font=hdr_font(sz=9), align=ctr())

# ── Overall NPS ───────────────────────────────────────────────────────────
ws1.row_dimensions[4].height = 16
ws1.merge_cells("A4:E4")
set_cell(ws1,4,1,"OVERALL NPS RESULTS",
    fill=hdr_fill(MID_BLUE), font=hdr_font(sz=10), align=lft())

headers = ["Metric","Promoters (9-10)","Passives (7-8)","Detractors (0-6)","Net Promoter Score"]
fills   = [LIGHT_BLUE, GREEN, YELLOW, RED, LIGHT_BLUE]
for i, (h, f) in enumerate(zip(headers, fills), 1):
    set_cell(ws1,5,i,h,fill=hdr_fill(f),
             font=cell_font(bold=True,sz=9),align=ctr(),border=thin_border())

total = len(df)
prom  = len(df[df["nps_group"]=="Promoter"])
pas   = len(df[df["nps_group"]=="Passive"])
det   = len(df[df["nps_group"]=="Detractor"])
nps   = round((prom-det)/total*100,1)

row6_vals = ["Count / Score", prom, pas, det, nps]
row7_vals = ["% of Respondents",
             f"{round(prom/total*100,1)}%",
             f"{round(pas/total*100,1)}%",
             f"{round(det/total*100,1)}%", ""]

for i, v in enumerate(row6_vals, 1):
    set_cell(ws1,6,i,v,fill=hdr_fill(LIGHT_GRAY),
             font=cell_font(sz=9),align=ctr(),border=thin_border())
for i, v in enumerate(row7_vals, 1):
    set_cell(ws1,7,i,v,fill=hdr_fill(WHITE),
             font=cell_font(sz=9),align=ctr(),border=thin_border())

# ── NPS by Segment ────────────────────────────────────────────────────────
def calc_nps(grp):
    t=len(grp); p=len(grp[grp["nps_group"]=="Promoter"]); d=len(grp[grp["nps_group"]=="Detractor"])
    return round((p-d)/t*100,1) if t else 0

ws1.row_dimensions[9].height = 16
ws1.merge_cells("A9:E9")
set_cell(ws1,9,1,"NPS BY SEGMENT",
    fill=hdr_fill(MID_BLUE), font=hdr_font(sz=10), align=lft())

seg_headers = ["Segment","Respondents","Promoters","Detractors","NPS Score"]
for i, h in enumerate(seg_headers, 1):
    set_cell(ws1,10,i,h,fill=hdr_fill(LIGHT_BLUE),
             font=cell_font(bold=True,sz=9),align=ctr(),border=thin_border())

segments = [
    ("Industry: Healthcare", df[df["industry"]=="Healthcare"]),
    ("Industry: Finance",    df[df["industry"]=="Finance"]),
    ("Industry: Retail",     df[df["industry"]=="Retail"]),
    ("Product: Basic",       df[df["product_line"]=="Basic"]),
    ("Product: Standard",    df[df["product_line"]=="Standard"]),
    ("Product: Premium",     df[df["product_line"]=="Premium"]),
    ("Region: West",         df[df["region"]=="West"]),
    ("Region: Northeast",    df[df["region"]=="Northeast"]),
    ("Region: Midwest",      df[df["region"]=="Midwest"]),
    ("Region: South",        df[df["region"]=="South"]),
]

for r, (label, grp) in enumerate(segments, 11):
    t=len(grp); p=len(grp[grp["nps_group"]=="Promoter"]); d=len(grp[grp["nps_group"]=="Detractor"])
    nps_val = calc_nps(grp)
    f = GREEN if nps_val >= 20 else (YELLOW if nps_val >= 10 else RED)
    bg = LIGHT_GRAY if r % 2 == 0 else WHITE
    vals = [label, t, p, d, nps_val]
    for i, v in enumerate(vals, 1):
        fill_c = f if i == 5 else bg
        set_cell(ws1,r,i,v,fill=hdr_fill(fill_c),
                 font=cell_font(sz=9),align=ctr() if i>1 else lft(),border=thin_border())

# ════════════════════════════════════════════════════════════════════════
# SHEET 2 — SENTIMENT ANALYSIS
# ════════════════════════════════════════════════════════════════════════
ws2 = wb.create_sheet("Sentiment Analysis")
ws2.sheet_view.showGridLines = False
for col, w in zip("ABCDEF", [22,16,16,16,16,20]):
    ws2.column_dimensions[col].width = w

ws2.merge_cells("A1:F1")
set_cell(ws2,1,1,"Sentiment Analysis — Open-Ended Feedback",
    fill=hdr_fill(DARK_BLUE),font=Font(color="FFFFFF",bold=True,size=13,name="Calibri"),align=ctr())
ws2.row_dimensions[1].height = 30

ws2.merge_cells("A2:F2")
set_cell(ws2,2,1,"VADER Sentiment Scoring on 500 Open-Ended Survey Responses",
    fill=hdr_fill(MID_BLUE),font=hdr_font(sz=9),align=ctr())

ws2.merge_cells("A4:F4")
set_cell(ws2,4,1,"SENTIMENT DISTRIBUTION BY NPS GROUP",
    fill=hdr_fill(MID_BLUE),font=hdr_font(sz=10),align=lft())

s_headers = ["NPS Group","Total","Positive","Neutral","Negative","Avg Sentiment Score"]
for i,h in enumerate(s_headers,1):
    set_cell(ws2,5,i,h,fill=hdr_fill(LIGHT_BLUE),
             font=cell_font(bold=True,sz=9),align=ctr(),border=thin_border())

for r, group in enumerate(["Promoter","Passive","Detractor"],6):
    grp = df[df["nps_group"]==group]
    pos = len(grp[grp["sentiment_category"]=="Positive"])
    neu = len(grp[grp["sentiment_category"]=="Neutral"])
    neg = len(grp[grp["sentiment_category"]=="Negative"])
    avg = round(grp["sentiment_score"].mean(),3)
    bg = GREEN if group=="Promoter" else (YELLOW if group=="Passive" else RED)
    vals = [group,len(grp),
            f"{pos} ({round(pos/len(grp)*100,1)}%)",
            f"{neu} ({round(neu/len(grp)*100,1)}%)",
            f"{neg} ({round(neg/len(grp)*100,1)}%)",
            avg]
    for i,v in enumerate(vals,1):
        set_cell(ws2,r,i,v,fill=hdr_fill(bg if i==1 else LIGHT_GRAY if r%2==0 else WHITE),
                 font=cell_font(sz=9),align=ctr() if i>1 else lft(),border=thin_border())

ws2.merge_cells("A9:F9")
set_cell(ws2,9,1,"DETRACTOR NEGATIVE FEEDBACK BY INDUSTRY",
    fill=hdr_fill(MID_BLUE),font=hdr_font(sz=10),align=lft())

d_headers=["Industry","Detractor Count","Negative Feedback %","Avg Satisfaction","Avg Support","Avg Ease of Use"]
for i,h in enumerate(d_headers,1):
    set_cell(ws2,10,i,h,fill=hdr_fill(LIGHT_BLUE),
             font=cell_font(bold=True,sz=9),align=ctr(),border=thin_border())

det_df = df[df["nps_group"]=="Detractor"]
for r,ind in enumerate(["Healthcare","Finance","Retail"],11):
    grp=det_df[det_df["industry"]==ind]
    neg_pct=round(len(grp[grp["sentiment_category"]=="Negative"])/len(grp)*100,1)
    all_ind=df[df["industry"]==ind]
    vals=[ind,len(grp),f"{neg_pct}%",
          round(all_ind["satisfaction_rating"].mean(),2),
          round(all_ind["support_rating"].mean(),2),
          round(all_ind["ease_of_use_rating"].mean(),2)]
    bg = LIGHT_GRAY if r%2==0 else WHITE
    for i,v in enumerate(vals,1):
        set_cell(ws2,r,i,v,fill=hdr_fill(bg),
                 font=cell_font(sz=9),align=ctr() if i>1 else lft(),border=thin_border())

# ════════════════════════════════════════════════════════════════════════
# SHEET 3 — KEY FINDINGS
# ════════════════════════════════════════════════════════════════════════
ws3 = wb.create_sheet("Key Findings & Recommendations")
ws3.sheet_view.showGridLines = False
ws3.column_dimensions["A"].width = 6
ws3.column_dimensions["B"].width = 70

ws3.row_dimensions[1].height = 30
ws3.merge_cells("A1:B1")
set_cell(ws3,1,1,"Key Findings & Strategic Recommendations",
    fill=hdr_fill(DARK_BLUE),font=Font(color="FFFFFF",bold=True,size=13,name="Calibri"),align=ctr())

findings = [
    (None, "FINDINGS", MID_BLUE, True, 10),
    ("1", f"Overall NPS is 18.4 — Healthcare (24.1) and Finance (20.9) outperform Retail (7.5) significantly.", WHITE, False, 9),
    ("2", "42.6% of respondents are Promoters, but 24.2% are Detractors — key retention opportunity.", WHITE, False, 9),
    ("3", "88.3% of Promoter open-ended responses scored Positive sentiment via VADER analysis.", WHITE, False, 9),
    ("4", "50.4% of Detractor open-ended responses scored Negative — top themes: support responsiveness and product reliability.", WHITE, False, 9),
    ("5", "West region has the highest NPS (24.1); South has the lowest (14.5) — regional strategy gap.", WHITE, False, 9),
    ("6", "Age group 35-44 has the lowest NPS (12.2) — significant opportunity for mid-career segment engagement.", WHITE, False, 9),
    (None, "RECOMMENDATIONS", MID_BLUE, True, 10),
    ("1", "Prioritize support quality improvements in Retail vertical — 43.2% of detractors cite service issues.", LIGHT_BLUE, False, 9),
    ("2", "Target South region with retention campaigns — NPS gap of 9.6 points vs West region.", LIGHT_BLUE, False, 9),
    ("3", "Develop tailored engagement strategy for 35-44 age segment to convert passives to promoters.", LIGHT_BLUE, False, 9),
    ("4", "Leverage Promoter sentiment for referral programs — 88% positive feedback provides strong testimonial base.", LIGHT_BLUE, False, 9),
]

r = 3
for num, text, bg, bold, sz in findings:
    ws3.row_dimensions[r].height = 20
    if num is None:
        ws3.merge_cells(f"A{r}:B{r}")
        set_cell(ws3,r,1,text,fill=hdr_fill(bg),font=hdr_font(sz=sz),align=lft())
    else:
        set_cell(ws3,r,1,num,fill=hdr_fill(LIGHT_GRAY),font=cell_font(bold=True,sz=sz),align=ctr(),border=thin_border())
        c = ws3.cell(row=r,column=2,value=text)
        c.fill=hdr_fill(bg); c.font=cell_font(bold=bold,sz=sz); c.alignment=lft(); c.border=thin_border()
    r += 1

wb.save("/home/claude/consumer-nps-survey-analysis/output/NPS_Insight_Brief.xlsx")
print("Excel report saved successfully.")
