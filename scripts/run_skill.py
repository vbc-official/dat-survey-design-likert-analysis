#!/usr/bin/env python3
"""Python runner and input validator for dat-survey-design-likert-analysis."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "213",
  "slug": "dat-survey-design-likert-analysis",
  "title": "Designing Unbiased Surveys and Analyzing Likert-Scale Results",
  "description": "Designs unbiased survey instruments with balanced Likert scales and analyzes ordinal response data using Top-2-Box percentages, NPS, non-parametric tests, and confidence intervals.",
  "category": "Data Analytics & Spreadsheets",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Research Objective",
      "detail": "Decisions the survey will inform and target respondent population."
    },
    {
      "field": "Draft Questions or Raw Responses",
      "detail": "Proposed survey items or exported CSV of respondent answers."
    },
    {
      "field": "Scale Definition",
      "detail": "Likert scale points (1-5, 1-7) or NPS (0-10) and any reverse-coded items."
    },
    {
      "field": "Comparison Segments",
      "detail": "Subgroups to compare (e.g., plan tier, tenure, region)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Audit Survey Instrument for Bias",
      "actions": [
        "Rewrite double-barreled questions ('How fast and helpful was support?') into separate single-concept items.",
        "Ensure balanced anchors (Strongly Disagree to Strongly Agree) and randomize option/item order where appropriate."
      ]
    },
    {
      "stepTitle": "Clean Responses and Reverse-Code Items",
      "actions": [
        "Remove speeders, straight-liners (identical answer to all items including reverse-coded checks), and incomplete spam.",
        "Invert reverse-coded items consistently (new_score = (scale_max + 1) - raw_score) before computing composite indices."
      ]
    },
    {
      "stepTitle": "Compute Distributions, Top-2-Box, and NPS",
      "actions": [
        "Calculate n, % per scale point, Top-2-Box %, Bottom-2-Box %, median, and mean for every item.",
        "For NPS (0-10), compute % Promoters (9-10) - % Detractors (0-6) with 95% confidence interval."
      ]
    },
    {
      "stepTitle": "Run Subgroup Comparisons",
      "actions": [
        "Use Mann-Whitney U / Kruskal-Wallis (for ordinal scores) or chi-square / z-test (for Top-2-Box proportions) across segments.",
        "Suppress or flag subgroups with n < 30 as directional only."
      ]
    },
    {
      "stepTitle": "Synthesize Findings and Priorities",
      "actions": [
        "Pair quantitative scores with coded open-ended themes to explain the 'why' behind low-scoring items.",
        "Rank improvement areas by high importance / low satisfaction."
      ]
    }
  ],
  "rules": [
    "Top-2-Box % = (Count(Score == 4) + Count(Score == 5)) / Total_Valid_Responses (on a 1-5 scale).",
    "NPS = (% Promoters [9-10] - % Detractors [0-6]) * 100, ranging from -100 to +100.",
    "Margin of Error (95% CI for proportion p) = 1.96 * sqrt(p * (1 - p) / n)."
  ],
  "pitfalls": [
    "Reporting only the mean (e.g., 3.0) when 50% answered 1 and 50% answered 5 (extreme polarization).",
    "Forgetting to reverse-code negatively worded questions before averaging an overall score.",
    "Drawing strong conclusions from a subgroup with n = 8 responses."
  ],
  "checklist": [
    "Bias-audited survey questionnaire (or data cleaning log for existing responses).",
    "Item-by-item summary table (n, distribution %, Top-2-Box %, median, mean, 95% CI).",
    "Statistically tested subgroup comparison table with low-n warnings.",
    "Prioritized action summary linking quantitative gaps to qualitative themes."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
