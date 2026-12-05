# 04 Testing

## Automated checks
Script: `tests/run_tests.py` (Playwright, headless Chromium). Results: `tests.csv`, `tests/results.json`. Run on 2026-12-06 on the final `src/index.html`: **17 of 17 PASS**.

| Area | Tests |
|---|---|
| Language switching (html lang, title, no empty text) | T-01–T-03 |
| Position kept, persistence | T-04, T-08 |
| Navigation, structure, head, alt, no http:// | T-05, T-09, T-10 |
| Email reveal and static HTML | T-06, T-07 |
| Keyboard, contrast | T-11, T-17 |
| Responsive 320 / 375 / 768 px, menu | T-14, T-15 |
| Privacy (EXIF, student ID) | T-16 |
| Console errors | T-13 |

**Problems found by the checks and fixed**
1. T-14 failed: a photo and a long Russian heading were wider than a 320–375 px screen. Fix: `min(28rem,100%)` for photos, `clamp()` and `overflow-wrap` for headings. Re-run: PASS.
2. T-04 failed once because the test tool scrolled the sticky button into view before clicking. The site was correct; the test now uses a real mouse click.

## Manual tests with other people
Not done yet. Fill this table after testing with at least one person who is not the author. Tests T-18 and T-19 in `tests.csv` stay PENDING until then.

| Date | Tester | Device and browser | Language read | What they did | Problems | Fixed? |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |

## Security review
| Check | Result |
|---|---|
| `innerHTML`, `eval` in the source | None found |
| Third-party scripts, fonts, CDNs | None (no external `src` or `href`) |
| `http://` in the source | None |
| Text insertion | `textContent` and `setAttribute` only |
| Email in static HTML | Not present; built on click |
| Cookies | None; localStorage holds only the language code |
| Not yet done | A security headers check on the live site (InfinityFree controls the headers) |
