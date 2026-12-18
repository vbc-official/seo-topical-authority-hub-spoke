#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="302"
SKILL_SLUG="seo-topical-authority-hub-spoke"
REPO_URL="https://github.com/vbc-official/seo-topical-authority-hub-spoke.git"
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
  printf '  - %s: %s\n' "Core Pillar Topic" "Broad commercial or strategic subject area where the brand wants to build defensible organic authority."
  printf '  - %s: %s\n' "Audience & Expertise Level" "Target reader roles, pain points, and technical sophistication from novice to practitioner."
  printf '  - %s: %s\n' "Existing Content Inventory" "Current blog posts, docs, or landing pages related to the topic that can serve as spokes or be merged."
  printf '  - %s: %s\n' "Conversion Targets" "Primary product pages, lead magnets, or demo CTAs that each cluster should feed."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Visual or tabular cluster blueprint showing 1 hub URL, all spoke URLs, target keywords, and search intents."
  printf '%s\n' "2. [ ] Internal linking matrix specifying source URL, destination URL, and recommended anchor text."
  printf '%s\n' "3. [ ] Phased publishing schedule grouped into Sprint 1 (Core Hub + BOFU Spokes) and Sprint 2 (Supporting Spokes)."
  printf '%s\n' "4. [ ] Confirmation that every existing related URL is either integrated into the cluster or redirected."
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
