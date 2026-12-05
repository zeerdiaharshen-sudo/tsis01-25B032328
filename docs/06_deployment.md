# 06 Deployment (InfinityFree)

## Steps
1. Create an InfinityFree account and a hosting account; choose a subdomain.
2. Turn on the free SSL certificate (HTTPS) in the control panel.
3. Open the File Manager, go to `htdocs/`, delete the default placeholder files.
4. Upload **only** `src/index.html` into `htdocs/`.
5. Open `https://<your-subdomain>.freedev.app` (it can take minutes to hours to start working).
6. Put the address in `submission.json` (`site_url`) and in `submission/04_Demo.txt`.
7. Tag the repository: `git tag v1.0` and push the tag.

## Post-launch checklist
| Check | Done |
|---|---|
| Address starts with `https://` and shows no browser warning | ☐ |
| Page loads with photos and styles | ☐ |
| KK, RU, EN buttons change text; address bar language does not matter | ☐ |
| Reload keeps the chosen language | ☐ |
| "Show email" reveals the link | ☐ |
| Menu works on a real phone | ☐ |
| No sideways scroll on a real phone | ☐ |
| Browser console has no errors | ☐ |
| `tests/run_tests.py` (edit `URL` to the live address) prints no FAIL | ☐ |
| Free hosting may show an interstitial or ads page in some regions: note it in known limitations if it happens | ☐ |
