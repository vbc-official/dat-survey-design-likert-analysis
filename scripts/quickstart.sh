#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="213"
SKILL_SLUG="dat-survey-design-likert-analysis"
REPO_URL="https://github.com/vbc-official/dat-survey-design-likert-analysis.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Research Objective" "Decisions the survey will inform and target respondent population."
  printf '  - %s: %s\n' "Draft Questions or Raw Responses" "Proposed survey items or exported CSV of respondent answers."
  printf '  - %s: %s\n' "Scale Definition" "Likert scale points (1-5, 1-7) or NPS (0-10) and any reverse-coded items."
  printf '  - %s: %s\n' "Comparison Segments" "Subgroups to compare (e.g., plan tier, tenure, region)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bias-audited survey questionnaire (or data cleaning log for existing responses)."
  printf '%s\n' "2. [ ] Item-by-item summary table (n, distribution %, Top-2-Box %, median, mean, 95% CI)."
  printf '%s\n' "3. [ ] Statistically tested subgroup comparison table with low-n warnings."
  printf '%s\n' "4. [ ] Prioritized action summary linking quantitative gaps to qualitative themes."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
