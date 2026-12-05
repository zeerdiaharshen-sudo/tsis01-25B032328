# TSIS #01 — Personal Website (Agarsyn Zerde)

Static trilingual (Kazakh / Russian / English) personal website, built with AI assistance (Claude) and verified by the author.

## Scope
One page, `src/index.html` (CSS, JavaScript and photos inline). Sections: intro, education, subjects, activities, projects, plans, contact, privacy. Not included: login, forms, backend, analytics, cookies.

## Repository layout
| Path | Content |
|---|---|
| `src/index.html` | The website |
| `tests/run_tests.py` | Automated browser checks |
| `docs/` | Requirements, privacy, design, testing, AI review, deployment, reflection, checkpoints, CSV files, diagrams |
| `ai/` | Six AI exchange records |
| `submission/` | `02_Source.txt`, `04_Demo.txt` |
| `submission.json`, `LICENSES.md`, `AGENTS.md` | Metadata, licenses, agent rules |

## Commands
```
python3 -m http.server 8000 --directory src      # run locally at http://localhost:8000
pip install playwright pillow && playwright install chromium
python3 tests/run_tests.py                       # automated checks, prints PASS/FAIL per test
```

## Deploy
Upload `src/index.html` to `htdocs/` on InfinityFree (see `docs/06_deployment.md`).

## Acceptance criteria
1. Buttons `data-testid="lang-kk|lang-ru|lang-en"` switch the text and `<html lang>`.
2. Eight `data-section` blocks exist: intro, education, subjects, activities, projects, plans, contact, privacy.
3. `<meta charset="utf-8">`, viewport meta and a meaningful `<title>` exist; every `<img>` has `alt`; the file has no `http://` link.
4. No horizontal scrolling at 320, 375 and 768 px in all three languages.
5. No student ID, phone, address, grades, documents or group photos; the email is not in the static HTML.
6. All tests in `docs/tests.csv` that are not PENDING are PASS.

## Before submitting
Fill `student_id`, `group`, `site_url`, `repo_url` in `submission.json`, then create the tag: `git tag v1.0`.
