# Designing Unbiased Surveys and Analyzing Likert-Scale Results (Thiết kế khảo sát khách quan và phân tích dữ liệu thang đo Likert)

> **Category / Danh mục:** Data Analytics & Spreadsheets | **Repository:** `vbc-official/dat-survey-design-likert-analysis` | **License:** MIT

- **EN:** Designs unbiased survey instruments with balanced Likert scales and analyzes ordinal response data using Top-2-Box percentages, NPS, non-parametric tests, and confidence intervals.
- **VI:** **Thiết kế khảo sát khách quan và phân tích dữ liệu thang đo Likert** - Thiết kế bảng hỏi khảo sát không thiên lệch với thang đo Likert cân bằng và phân tích dữ liệu thứ bậc bằng chỉ số Top-2-Box, NPS, kiểm định phi tham số và khoảng tin cậy.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Designing Unbiased Surveys and Analyzing Likert-Scale Results** (**Thiết kế khảo sát khách quan và phân tích dữ liệu thang đo Likert**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Drafting customer satisfaction (CSAT), NPS, employee engagement, or UX research questionnaires.
- Analyzing Likert-scale survey results across segments without misusing parametric assumptions on tiny or skewed samples.
- Calculating margin of error and minimum sample sizes for survey representativeness.

**Sample Prompts (EN / VI):**
- *"Use `dat-survey-design-likert-analysis` to execute Designing Unbiased Surveys and Analyzing Likert-Scale Results for my current project."*
- *"Áp dụng skill `dat-survey-design-likert-analysis` (Thiết kế khảo sát khách quan và phân tích dữ liệu thang đo Likert) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Designing Unbiased Surveys and Analyzing Likert-Scale Results."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Eliminate leading, double-barreled, and loaded questions; use balanced symmetric response scales (e.g., 5-point or 7-point).
- Report Top-2-Box (% Agree/Strongly Agree) and full distribution alongside mean scores so bimodal polarization is visible.
- Check non-response bias and segment sample sizes before claiming differences between groups.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Research Objective** | Decisions the survey will inform and target respondent population. |
| **Draft Questions or Raw Responses** | Proposed survey items or exported CSV of respondent answers. |
| **Scale Definition** | Likert scale points (1-5, 1-7) or NPS (0-10) and any reverse-coded items. |
| **Comparison Segments** | Subgroups to compare (e.g., plan tier, tenure, region). |

**Sample JSON Payload (`input.json`):**
```json
{
  "Research Objective": "<Decisions the survey will inform and target resp>",
  "Draft Questions or Raw Responses": "<Proposed survey items or exported CSV of respond>",
  "Scale Definition": "<Likert scale points (1-5, 1-7) or NPS (0-10) and>",
  "Comparison Segments": "<Subgroups to compare (e.g., plan tier, tenure, r>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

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

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Top-2-Box % = (Count(Score == 4) + Count(Score == 5)) / Total_Valid_Responses (on a 1-5 scale).
- NPS = (% Promoters [9-10] - % Detractors [0-6]) * 100, ranging from -100 to +100.
- Margin of Error (95% CI for proportion p) = 1.96 * sqrt(p * (1 - p) / n).

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Reporting only the mean (e.g., 3.0) when 50% answered 1 and 50% answered 5 (extreme polarization).
- [!] Forgetting to reverse-code negatively worded questions before averaging an overall score.
- [!] Drawing strong conclusions from a subgroup with n = 8 responses.

### Verification Checklist
- [ ] Bias-audited survey questionnaire (or data cleaning log for existing responses).
- [ ] Item-by-item summary table (n, distribution %, Top-2-Box %, median, mean, 95% CI).
- [ ] Statistically tested subgroup comparison table with low-n warnings.
- [ ] Prioritized action summary linking quantitative gaps to qualitative themes.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/dat-survey-design-likert-analysis.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\dat-survey-design-likert-analysis` (Windows) or `~/.gemini/config/plugins/dat-survey-design-likert-analysis` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/dat-survey-design-likert-analysis/` into `.agents/skills/dat-survey-design-likert-analysis` or `.claude/skills/dat-survey-design-likert-analysis`.

### Repository Layout / Cấu trúc tệp
```text
dat-survey-design-likert-analysis/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/dat-survey-design-likert-analysis/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
