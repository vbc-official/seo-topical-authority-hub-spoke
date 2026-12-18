#!/usr/bin/env python3
"""Python runner and input validator for seo-topical-authority-hub-spoke."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "302",
  "slug": "seo-topical-authority-hub-spoke",
  "title": "Building Hub-and-Spoke Topical Authority Content Clusters",
  "description": "Designs comprehensive hub-and-spoke topic clusters with structured internal linking, semantic subtopic coverage, and clear anchor text hierarchies to establish domain-level topical authority.",
  "category": "SEO, Content & Copywriting",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Core Pillar Topic",
      "detail": "Broad commercial or strategic subject area where the brand wants to build defensible organic authority."
    },
    {
      "field": "Audience & Expertise Level",
      "detail": "Target reader roles, pain points, and technical sophistication from novice to practitioner."
    },
    {
      "field": "Existing Content Inventory",
      "detail": "Current blog posts, docs, or landing pages related to the topic that can serve as spokes or be merged."
    },
    {
      "field": "Conversion Targets",
      "detail": "Primary product pages, lead magnets, or demo CTAs that each cluster should feed."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Define Cluster Boundaries and Hub Scope",
      "actions": [
        "Establish the exact scope of the hub page so it covers all core facets of the parent topic without cannibalizing commercial product pages.",
        "Define the hub's URL slug, primary keyword, and role as the central navigation node."
      ]
    },
    {
      "stepTitle": "Map Exhaustive Spoke Subtopics",
      "actions": [
        "Decompose the parent topic into 8 to 20 distinct subtopics using SERP People Also Ask, competitor topic trees, and customer support questions.",
        "Verify each spoke targets a unique search intent and adds non-overlapping depth."
      ]
    },
    {
      "stepTitle": "Design Bidirectional Internal Linking Graph",
      "actions": [
        "Specify exact contextual anchor text rules from the hub to each spoke and from every spoke back to the hub.",
        "Map lateral links between sequential or complementary spokes (for example, setup guide -> troubleshooting -> advanced optimization)."
      ]
    },
    {
      "stepTitle": "Assign Content Formats and Conversion Bridges",
      "actions": [
        "Match each spoke to the right format (how-to guide, checklist, template, glossary entry, or comparison) and word-count range.",
        "Embed relevant, non-intrusive product or lead-magnet bridges tailored to each spoke's funnel stage."
      ]
    },
    {
      "stepTitle": "Sequence Publishing and Measure Cluster Lift",
      "actions": [
        "Order production so the hub and highest-intent spokes launch first, followed by supporting educational spokes.",
        "Track cluster-level impressions, average position, and internal link crawl depth in Search Console."
      ]
    }
  ],
  "rules": [
    "Hub-to-Spoke Ratio: 1 comprehensive hub page supported by 8-20 focused spoke pages.",
    "Anchor Text Diversity: Use exact-match anchors sparingly (< 30%); rely on descriptive partial-match and natural phrase anchors.",
    "Zero Orphan Rule: Every spoke page must have at least 3 incoming internal links (1 from the hub + 2 from sibling spokes or nav)."
  ],
  "pitfalls": [
    "Publishing a hub page that is merely a thin list of links with no substantial overview or original synthesis.",
    "Creating overlapping spokes that target slight variations of the same question.",
    "Forgetting to update older spoke articles with links to newly published cluster members."
  ],
  "checklist": [
    "Visual or tabular cluster blueprint showing 1 hub URL, all spoke URLs, target keywords, and search intents.",
    "Internal linking matrix specifying source URL, destination URL, and recommended anchor text.",
    "Phased publishing schedule grouped into Sprint 1 (Core Hub + BOFU Spokes) and Sprint 2 (Supporting Spokes).",
    "Confirmation that every existing related URL is either integrated into the cluster or redirected."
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
