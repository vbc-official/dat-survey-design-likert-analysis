#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
