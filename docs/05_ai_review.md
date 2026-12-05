# 05 AI review log

Decisions were made by the author after reading each suggestion. Commit hashes are added after `git commit` (replace `<hash>`).

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
|---|---|---|---|---|
| R-01 | Write all text with `textContent` and `setAttribute`, never `innerHTML` | accepted | Removes injection risk (NFR-08); translations need no HTML | `<hash>`, `src/index.html`; security review in `04_testing.md` (0 matches for innerHTML/eval) |
| R-02 | Keep kk, ru and en dictionaries with identical keys and check them by script | accepted | A missing key would show a blank in one language (NFR-07) | `<hash>`, `src/index.html` I18N; T-01–T-03 (no empty text nodes) |
| R-03 | Add `data-testid` on language buttons and menu, and `data-section` on the eight blocks | accepted | The automated checker needs stable markers; they do not change the look | `<hash>`, `src/index.html`; T-09 PASS |
| R-04 | After a language switch, restore position with `window.scrollBy(...)` | corrected | First version animated because CSS has `scroll-behavior: smooth`; changed to `behavior: 'instant'` | `<hash>`, `src/index.html` setLang; T-04 PASS |
| R-05 | Make images and headings fit small screens | corrected | First fix (`max-width: 28rem`) still overflowed at 320–375 px; changed to `min(28rem,100%)` and a `clamp()` heading size | `<hash>`, `src/index.html` CSS; T-14 PASS |
| R-06 | Use Tailwind CDN and a form service (Formspree) for the contact form | rejected | CDN is a third-party script and not for production; a form service collects visitors' data. Click-to-reveal `mailto:` is enough | `docs/03_design.md` D2, D3; T-10 PASS (no external links) |
