---
name: dat-survey-design-likert-analysis
description: >-
  Use when: Drafting customer satisfaction (CSAT), NPS, employee engagement, or UX research questionnaires. Designs unbiased survey instruments with balanced Likert scales and analyzes ordinal response data using Top-2-Box percentages, NPS, non-parametric tests, and confidence intervals. Produces: Bias-audited survey questionnaire (or data cleaning log for existing responses). | Kích hoạt khi cần: Thiết kế khảo sát khách quan và phân tích dữ liệu thang đo Likert - Thiết kế bảng hỏi khảo sát không thiên lệch với thang đo Likert cân bằng và phân tích dữ liệu thứ bậc bằng chỉ số Top-2-Box, NPS, kiểm định phi tham số và khoảng tin cậy..
---

# Designing Unbiased Surveys and Analyzing Likert-Scale Results (Thiết kế khảo sát khách quan và phân tích dữ liệu thang đo Likert)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Data Analytics & Spreadsheets | **Repository:** `vbc-official/dat-survey-design-likert-analysis`
> **VI Summary:** Thiết kế bảng hỏi khảo sát không thiên lệch với thang đo Likert cân bằng và phân tích dữ liệu thứ bậc bằng chỉ số Top-2-Box, NPS, kiểm định phi tham số và khoảng tin cậy.

## 1. When to Use / Khi nào kích hoạt
- Drafting customer satisfaction (CSAT), NPS, employee engagement, or UX research questionnaires.
- Analyzing Likert-scale survey results across segments without misusing parametric assumptions on tiny or skewed samples.
- Calculating margin of error and minimum sample sizes for survey representativeness.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Eliminate leading, double-barreled, and loaded questions; use balanced symmetric response scales (e.g., 5-point or 7-point).
- Report Top-2-Box (% Agree/Strongly Agree) and full distribution alongside mean scores so bimodal polarization is visible.
- Check non-response bias and segment sample sizes before claiming differences between groups.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Research Objective** | Decisions the survey will inform and target respondent population. |
| **Draft Questions or Raw Responses** | Proposed survey items or exported CSV of respondent answers. |
| **Scale Definition** | Likert scale points (1-5, 1-7) or NPS (0-10) and any reverse-coded items. |
| **Comparison Segments** | Subgroups to compare (e.g., plan tier, tenure, region). |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Audit Survey Instrument for Bias
  - Rewrite double-barreled questions ('How fast and helpful was support?') into separate single-concept items.
  - Ensure balanced anchors (Strongly Disagree to Strongly Agree) and randomize option/item order where appropriate.

### Step 2: Clean Responses and Reverse-Code Items
  - Remove speeders, straight-liners (identical answer to all items including reverse-coded checks), and incomplete spam.
  - Invert reverse-coded items consistently (new_score = (scale_max + 1) - raw_score) before computing composite indices.

### Step 3: Compute Distributions, Top-2-Box, and NPS
  - Calculate n, % per scale point, Top-2-Box %, Bottom-2-Box %, median, and mean for every item.
  - For NPS (0-10), compute % Promoters (9-10) - % Detractors (0-6) with 95% confidence interval.

### Step 4: Run Subgroup Comparisons
  - Use Mann-Whitney U / Kruskal-Wallis (for ordinal scores) or chi-square / z-test (for Top-2-Box proportions) across segments.
  - Suppress or flag subgroups with n < 30 as directional only.

### Step 5: Synthesize Findings and Priorities
  - Pair quantitative scores with coded open-ended themes to explain the 'why' behind low-scoring items.
  - Rank improvement areas by high importance / low satisfaction.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Top-2-Box % = (Count(Score == 4) + Count(Score == 5)) / Total_Valid_Responses (on a 1-5 scale).
- NPS = (% Promoters [9-10] - % Detractors [0-6]) * 100, ranging from -100 to +100.
- Margin of Error (95% CI for proportion p) = 1.96 * sqrt(p * (1 - p) / n).

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Reporting only the mean (e.g., 3.0) when 50% answered 1 and 50% answered 5 (extreme polarization).
- [!] Forgetting to reverse-code negatively worded questions before averaging an overall score.
- [!] Drawing strong conclusions from a subgroup with n = 8 responses.

### Verification Checklist
- [ ] Bias-audited survey questionnaire (or data cleaning log for existing responses).
- [ ] Item-by-item summary table (n, distribution %, Top-2-Box %, median, mean, 95% CI).
- [ ] Statistically tested subgroup comparison table with low-n warnings.
- [ ] Prioritized action summary linking quantitative gaps to qualitative themes.
