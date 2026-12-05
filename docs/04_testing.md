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
Manual test with another person (done 2026-12-06 on the live site https://25b032328.freedev.app):

| Tester | Device | What was done | Result reported by the tester | Defects |
|---|---|---|---|---|
| Marua (not the author) | iPhone 14 Pro Max | Opened the live site, switched KK / RU / EN, scrolled, used the menu | No problems | None reported |

Limits: one tester and one device; Android was not tested; the tester's answer is a verbal report without a screenshot. Tests T-18 and T-19 in `tests.csv` record this result.

