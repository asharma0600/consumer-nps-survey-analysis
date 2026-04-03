-- ============================================================
-- Consumer NPS & Sentiment Analysis — SQL Queries
-- Author: Alisha Sharma
-- Dataset: nps_analysis_output.csv (loaded into table: nps_survey)
-- ============================================================


-- ── 1. Overall NPS Score ─────────────────────────────────────────────────

SELECT
    COUNT(*)                                                        AS total_respondents,
    SUM(CASE WHEN nps_score >= 9 THEN 1 ELSE 0 END)                AS promoters,
    SUM(CASE WHEN nps_score BETWEEN 7 AND 8 THEN 1 ELSE 0 END)     AS passives,
    SUM(CASE WHEN nps_score <= 6 THEN 1 ELSE 0 END)                AS detractors,
    ROUND(
        (SUM(CASE WHEN nps_score >= 9 THEN 1.0 ELSE 0 END) -
         SUM(CASE WHEN nps_score <= 6 THEN 1.0 ELSE 0 END))
        / COUNT(*) * 100, 1
    )                                                               AS nps_score
FROM nps_survey;


-- ── 2. NPS by Industry ───────────────────────────────────────────────────

SELECT
    industry,
    COUNT(*)                                                        AS total_respondents,
    SUM(CASE WHEN nps_group = 'Promoter'  THEN 1 ELSE 0 END)       AS promoters,
    SUM(CASE WHEN nps_group = 'Detractor' THEN 1 ELSE 0 END)       AS detractors,
    ROUND(
        (SUM(CASE WHEN nps_group = 'Promoter'  THEN 1.0 ELSE 0 END) -
         SUM(CASE WHEN nps_group = 'Detractor' THEN 1.0 ELSE 0 END))
        / COUNT(*) * 100, 1
    )                                                               AS nps_score
FROM nps_survey
GROUP BY industry
ORDER BY nps_score DESC;


-- ── 3. NPS by Product Line ───────────────────────────────────────────────

SELECT
    product_line,
    COUNT(*)                                                        AS total_respondents,
    ROUND(AVG(satisfaction_rating), 2)                             AS avg_satisfaction,
    ROUND(AVG(ease_of_use_rating), 2)                              AS avg_ease_of_use,
    ROUND(AVG(support_rating), 2)                                  AS avg_support,
    ROUND(
        (SUM(CASE WHEN nps_group = 'Promoter'  THEN 1.0 ELSE 0 END) -
         SUM(CASE WHEN nps_group = 'Detractor' THEN 1.0 ELSE 0 END))
        / COUNT(*) * 100, 1
    )                                                               AS nps_score
FROM nps_survey
GROUP BY product_line
ORDER BY nps_score DESC;


-- ── 4. NPS by Region ────────────────────────────────────────────────────

SELECT
    region,
    COUNT(*)                                                        AS total_respondents,
    ROUND(
        (SUM(CASE WHEN nps_group = 'Promoter'  THEN 1.0 ELSE 0 END) -
         SUM(CASE WHEN nps_group = 'Detractor' THEN 1.0 ELSE 0 END))
        / COUNT(*) * 100, 1
    )                                                               AS nps_score,
    ROUND(AVG(satisfaction_rating), 2)                             AS avg_satisfaction
FROM nps_survey
GROUP BY region
ORDER BY nps_score DESC;


-- ── 5. Sentiment Distribution by NPS Group ───────────────────────────────

SELECT
    nps_group,
    COUNT(*)                                                                AS total,
    SUM(CASE WHEN sentiment_category = 'Positive' THEN 1 ELSE 0 END)       AS positive_count,
    SUM(CASE WHEN sentiment_category = 'Neutral'  THEN 1 ELSE 0 END)       AS neutral_count,
    SUM(CASE WHEN sentiment_category = 'Negative' THEN 1 ELSE 0 END)       AS negative_count,
    ROUND(AVG(sentiment_score), 3)                                          AS avg_sentiment_score,
    ROUND(
        SUM(CASE WHEN sentiment_category = 'Negative' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1
    )                                                                       AS pct_negative_feedback
FROM nps_survey
GROUP BY nps_group
ORDER BY CASE nps_group
    WHEN 'Promoter' THEN 1
    WHEN 'Passive'  THEN 2
    WHEN 'Detractor' THEN 3
END;


-- ── 6. Detractor Analysis — Negative Feedback Concentration ──────────────

SELECT
    industry,
    product_line,
    COUNT(*)                                                                AS detractor_count,
    ROUND(AVG(satisfaction_rating), 2)                                     AS avg_satisfaction,
    ROUND(AVG(support_rating), 2)                                          AS avg_support_rating,
    ROUND(
        SUM(CASE WHEN sentiment_category = 'Negative' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1
    )                                                                       AS pct_negative_feedback
FROM nps_survey
WHERE nps_group = 'Detractor'
GROUP BY industry, product_line
ORDER BY pct_negative_feedback DESC;


-- ── 7. Purchase Intent by NPS Group and Industry ─────────────────────────

SELECT
    industry,
    nps_group,
    COUNT(*)                                                                AS respondents,
    SUM(CASE WHEN would_purchase_again = 'Yes' THEN 1 ELSE 0 END)          AS would_repurchase,
    ROUND(
        SUM(CASE WHEN would_purchase_again = 'Yes' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 1
    )                                                                       AS repurchase_rate_pct
FROM nps_survey
GROUP BY industry, nps_group
ORDER BY industry,
    CASE nps_group WHEN 'Promoter' THEN 1 WHEN 'Passive' THEN 2 ELSE 3 END;


-- ── 8. Age Group Satisfaction & NPS Summary ──────────────────────────────

SELECT
    age_group,
    COUNT(*)                                                                AS respondents,
    ROUND(AVG(nps_score), 1)                                               AS avg_nps_score,
    ROUND(AVG(satisfaction_rating), 2)                                     AS avg_satisfaction,
    ROUND(
        (SUM(CASE WHEN nps_group = 'Promoter'  THEN 1.0 ELSE 0 END) -
         SUM(CASE WHEN nps_group = 'Detractor' THEN 1.0 ELSE 0 END))
        / COUNT(*) * 100, 1
    )                                                                       AS nps_score
FROM nps_survey
GROUP BY age_group
ORDER BY age_group;
