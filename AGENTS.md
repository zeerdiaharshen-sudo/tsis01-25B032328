# AGENTS.md — rules for AI coding agents

## Scope
Edit only `src/index.html`, `tests/`, and files in `docs/`, `ai/`, `submission/`. Keep the site as one static file.

## Commands
- Serve: `python3 -m http.server 8000 --directory src`
- Test: `python3 tests/run_tests.py` (must print no FAIL)

## Rules
- Every visible string lives in the I18N object (kk, ru, en) with identical keys.
- Write text with `textContent` and `setAttribute`; never `innerHTML`, `eval` or inline event handlers other than the image `onerror`.
- Required markers must stay: `data-testid="lang-kk|lang-ru|lang-en|menu"`; `data-section` = intro, education, subjects, activities, projects, plans, contact, privacy; `<html lang>` follows the chosen language.
- No `http://` links, no third-party script, font or CDN, no cookies, no tracking.
- Never add: student ID, phone, address, grades, official documents (including admission notices), group photos, employer name, Kazakhstan school name, or the email as static text.
- Images: single-person or no-person only, EXIF removed, `alt` required.
- Never mark a test PASS unless it was actually run; use PENDING otherwise.

## Acceptance
See "Acceptance criteria" in `README.md`.
