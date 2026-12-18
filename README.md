# Building Hub-and-Spoke Topical Authority Content Clusters (Xây dựng cụm nội dung Topical Authority theo mô hình Hub-and-Spoke)

> **Category / Danh mục:** SEO, Content & Copywriting | **Repository:** `vbc-official/seo-topical-authority-hub-spoke` | **License:** MIT

- **EN:** Designs comprehensive hub-and-spoke topic clusters with structured internal linking, semantic subtopic coverage, and clear anchor text hierarchies to establish domain-level topical authority.
- **VI:** **Xây dựng cụm nội dung Topical Authority theo mô hình Hub-and-Spoke** - Thiết kế hệ thống cụm chủ đề Hub-and-Spoke với liên kết nội bộ có cấu trúc, độ phủ chủ đề phụ theo ngữ nghĩa và phân cấp anchor text rõ ràng để khẳng định uy tín tên miền.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Building Hub-and-Spoke Topical Authority Content Clusters** (**Xây dựng cụm nội dung Topical Authority theo mô hình Hub-and-Spoke**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Launching a new content vertical where the domain currently lacks ranking credibility.
- Outranking high-DR competitors on competitive head terms by covering every supporting subtopic thoroughly.
- Restructuring scattered blog posts into an intentional, crawlable pillar-and-cluster architecture.
- Planning a quarterly editorial calendar around 2 to 4 core revenue-aligned themes.

**Sample Prompts (EN / VI):**
- *"Use `seo-topical-authority-hub-spoke` to execute Building Hub-and-Spoke Topical Authority Content Clusters for my current project."*
- *"Áp dụng skill `seo-topical-authority-hub-spoke` (Xây dựng cụm nội dung Topical Authority theo mô hình Hub-and-Spoke) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Building Hub-and-Spoke Topical Authority Content Clusters."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- A pillar (hub) page provides comprehensive breadth across the parent topic and links out to every spoke; spokes go deep on one specific subtopic.
- Every spoke must link back to its parent hub with descriptive, natural anchor text and cross-link to closely related sibling spokes.
- Cluster completeness beats isolated high-volume posts: cover beginner, operational, comparison, and troubleshooting angles within the topic.
- Keep click depth shallow so users and crawlers reach any spoke within 2 to 3 clicks from the hub or navigation.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Core Pillar Topic** | Broad commercial or strategic subject area where the brand wants to build defensible organic authority. |
| **Audience & Expertise Level** | Target reader roles, pain points, and technical sophistication from novice to practitioner. |
| **Existing Content Inventory** | Current blog posts, docs, or landing pages related to the topic that can serve as spokes or be merged. |
| **Conversion Targets** | Primary product pages, lead magnets, or demo CTAs that each cluster should feed. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Core Pillar Topic": "<Broad commercial or strategic subject area where>",
  "Audience & Expertise Level": "<Target reader roles, pain points, and technical >",
  "Existing Content Inventory": "<Current blog posts, docs, or landing pages relat>",
  "Conversion Targets": "<Primary product pages, lead magnets, or demo CTA>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Define Cluster Boundaries and Hub Scope
  - Establish the exact scope of the hub page so it covers all core facets of the parent topic without cannibalizing commercial product pages.
  - Define the hub's URL slug, primary keyword, and role as the central navigation node.

### Step 2: Map Exhaustive Spoke Subtopics
  - Decompose the parent topic into 8 to 20 distinct subtopics using SERP People Also Ask, competitor topic trees, and customer support questions.
  - Verify each spoke targets a unique search intent and adds non-overlapping depth.

### Step 3: Design Bidirectional Internal Linking Graph
  - Specify exact contextual anchor text rules from the hub to each spoke and from every spoke back to the hub.
  - Map lateral links between sequential or complementary spokes (for example, setup guide -> troubleshooting -> advanced optimization).

### Step 4: Assign Content Formats and Conversion Bridges
  - Match each spoke to the right format (how-to guide, checklist, template, glossary entry, or comparison) and word-count range.
  - Embed relevant, non-intrusive product or lead-magnet bridges tailored to each spoke's funnel stage.

### Step 5: Sequence Publishing and Measure Cluster Lift
  - Order production so the hub and highest-intent spokes launch first, followed by supporting educational spokes.
  - Track cluster-level impressions, average position, and internal link crawl depth in Search Console.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Hub-to-Spoke Ratio: 1 comprehensive hub page supported by 8-20 focused spoke pages.
- Anchor Text Diversity: Use exact-match anchors sparingly (< 30%); rely on descriptive partial-match and natural phrase anchors.
- Zero Orphan Rule: Every spoke page must have at least 3 incoming internal links (1 from the hub + 2 from sibling spokes or nav).

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Publishing a hub page that is merely a thin list of links with no substantial overview or original synthesis.
- [!] Creating overlapping spokes that target slight variations of the same question.
- [!] Forgetting to update older spoke articles with links to newly published cluster members.

### Verification Checklist
- [ ] Visual or tabular cluster blueprint showing 1 hub URL, all spoke URLs, target keywords, and search intents.
- [ ] Internal linking matrix specifying source URL, destination URL, and recommended anchor text.
- [ ] Phased publishing schedule grouped into Sprint 1 (Core Hub + BOFU Spokes) and Sprint 2 (Supporting Spokes).
- [ ] Confirmation that every existing related URL is either integrated into the cluster or redirected.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/seo-topical-authority-hub-spoke.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\seo-topical-authority-hub-spoke` (Windows) or `~/.gemini/config/plugins/seo-topical-authority-hub-spoke` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/seo-topical-authority-hub-spoke/` into `.agents/skills/seo-topical-authority-hub-spoke` or `.claude/skills/seo-topical-authority-hub-spoke`.

### Repository Layout / Cấu trúc tệp
```text
seo-topical-authority-hub-spoke/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/seo-topical-authority-hub-spoke/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
