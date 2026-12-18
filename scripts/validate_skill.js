#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
