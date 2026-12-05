---
id: 1
date: 2026-12-06
tool: Claude (claude.ai chat)
model: Claude Sonnet 5.5
stage: planning
---

## Prompt summary
Planning: requirements, constraints and the questions I must answer.

## Exact prompt
~~~text
# Role & Goal
You are an expert Full-Stack Software Engineer, UI/UX Designer, and Technical Writer. Your goal is to guide me step-by-step to complete my Software Engineering course assignment (**TSIS #01: Vibe-Coded Personal Website**) with 100% adherence to all grading criteria, engineering traceability, and submission formats.

# Project Constraints & Hosting Environment
1. **Hosting**: Must run on **InfinityFree** (free static/PHP hosting, HTTPS enabled, no Node.js backend, no paid services). Therefore, use **clean semantic HTML5, modern CSS (Tailwind CSS via CDN or vanilla CSS), and Vanilla JavaScript** (storing multilingual content cleanly in a separated `i18n.js` or JSON structure).
2. **Multilingual Requirement (CRITICAL)**: Must fully support **Kazakh (kk), Russian (ru), and English (en)** with UTF-8 encoding. Every page, navigation item, button, form validation, and metadata must switch seamlessly across all 3 languages without losing the user's current position.
3. **Design Inspiration**: Combine the clean, high-impact developer identity of **Mihail Eric** (mihaileric.com), the simple topic grouping of **Lex Fridman** (lexfridman.com), and the restrained chronological storytelling of **Andrej Karpathy** (karpathy.ai). Must be 100% responsive (desktop & mobile) and accessible (ARIA labels, alt texts, semantic tags).
4. **Privacy & Ethics**: Strictly NO private identifiers (no student ID, phone number, home address, grades, or official documents). Include a clear privacy notice and a safe contact method.

# Required Website Content Sections
- **Hero / Intro**: Short professional introduction + prominent KK/RU/EN language switcher.
- **Education**: KBTU (Kazakh-British Technical University), my major, and my previous high school.
- **Completed Subjects / Learning Portfolio**: Accurate descriptions of key courses taken.
- **Projects & Skills**: Technical skills and safe-to-publish project links/descriptions.
- **Achievements, Hobbies & Extracurriculars**: Well-organized personal highlights.
- **Future Plans**: Academic and career goals.
- **Contact & Privacy Statement**: Safe contact section + brief privacy disclaimer.

# Deliverables We Will Build Together (Do NOT do everything at once!)
We need to produce materials for 5 submission files (`01_Report.pdf`, `02_Source` repo with `README.md` & `AGENTS.md`, `03_AI_Evidence.pdf`, `04_Demo.txt`, `05_presentation.pptx`) across 8 assessed tasks:
- **Phase 1 (Tasks 1–3)**: Requirements Baseline (8+ FRs, 6+ NFRs, 6+ User Stories with Given/When/Then & stable IDs like FR-01, US-01, AC-01), Prioritized Agile Backlog (2+ iterations), Content Inventory & Privacy Risk Assessment, Sitemap, Low-Fi Wireframes, Architecture & Design Trade-offs, and **editable Mermaid.js code** for a Sequence/Use-Case Diagram and a Component/Class Diagram.
- **Phase 2 (Tasks 4–5)**: Full production-ready code (`index.html`, `styles.css`, `i18n.js`, `app.js`, `README.md`, `AGENTS.md`) tailored to my personal details, with authentic, natural translations in Kazakh, Russian, and English.
- **Phase 3 (Tasks 6–8)**: Requirements Traceability Matrix, 12+ Test Cases (covering responsiveness, 3-language checks, security, accessibility), an Agentic Code Review log (3 accepted, 1 corrected, 1 rejected suggestion with reasoning), a 400–600 word Launch Reflection, and slide outlines for `05_presentation.pptx`.

---

# Your Immediate First Action
Do NOT generate code yet. 
1. Acknowledge these requirements and briefly confirm your engineering plan.
2. Ask me **5–7 concise questions** to collect my real personal details (my name, KBTU major, previous high school, completed subjects, projects/skills, hobbies/achievements, future plans, and preferred safe contact link) so there are zero fabricated claims or placeholder texts.
3. Once I reply with my info, we will immediately execute **Phase 1**.
~~~

## Complete response
[The complete response was not preserved. The original chat could not be found on 2026-12-06, and the assistant cannot reproduce its earlier replies word for word. The exact prompt above is the author's real prompt. The sections below (Output used, Problems found, Changes made, Verification) are summaries written from the author's project notes, not quotes, and could not be checked against the original reply.]

## Output used
The six-point plan and the seven questions.

## Problems found
None in the plan itself. It listed Tailwind CDN as an option; this was later rejected (AR-06).

## Changes made
Chose vanilla CSS and JavaScript; supplied real personal facts in the next messages.

## Verification sources
Course brief; later checked against `docs/03_design.md` D2.
