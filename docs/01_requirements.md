# 01 Requirements

## Audience
- Classmates, teachers and recruiters who want to see education, courses and plans.
- Parents and students looking for a Chinese tutor.
- Visitors who read Kazakh, Russian or English.

## Goal
One small, fast, safe website in which the author presents her studies, languages and plans in Kazakh, Russian and English, without publishing private data.

## Scope
**In scope:** eight sections (intro, education, subjects, activities, projects, plans, contact, privacy), language switcher, click-to-reveal email, responsive and accessible layout, light and dark theme.
**Out of scope:** login, contact form, database, analytics, cookies, blog, group photos.

## Requirements
The full list is in `requirements.csv` (12 FR, 8 NFR, 8 US, 9 AC). Summary:

| Group | IDs | Main idea |
|---|---|---|
| Language | FR-01..03, US-01..02, AC-01..02 | Three languages, same place after switching |
| Content | FR-04..09, US-03..04, AC-03..04 | Education, courses, skills, activities, plans |
| Contact and privacy | FR-10..11, US-05, US-08, AC-05, AC-06, AC-09 | Hidden email, no sensitive data |
| Usability | FR-12, US-06..07, AC-07..08 | Mobile, keyboard, contrast |

## Risks
| Risk | Effect | Response |
|---|---|---|
| Private data published by mistake | Privacy harm, lost marks | Content rules in `02_content_privacy.md`; privacy scan in test T16 |
| Translation sounds unnatural | Poor reading in Kazakh or Russian | Author reviews texts; test T19 with another reader |
| Layout breaks in long Russian words | Sideways scroll | Test T14 at 320, 375, 768 px |
| Missing content (projects) | Site looks thin | State it honestly; add projects when real |
| AI invents facts | False claims | Author supplies every fact; `docs/05_ai_review.md` |

## Iteration plan
| Iteration | Goal | Requirements |
|---|---|---|
| 1 | Working skeleton in three languages | FR-01..06, FR-12, NFR-02..04, NFR-06..08 |
| 2 | Full content, privacy, polish | FR-07..11, NFR-01, NFR-05 |
| Later | Contact form, course notes, projects | not in v1.0 |
