# 03 Design

## Architecture
A single static file, `src/index.html`, with three modules: (1) styles, (2) I18N data for kk, ru, en, (3) app logic. The page has no server, no database and no external request. The browser stores only the language code. Diagram: `diagrams/architecture.mmd`. Language-switch flow: `diagrams/sequence.mmd`.

## Design decisions and trade-offs
| # | Decision | Alternative | Why chosen | Cost |
|---|---|---|---|---|
| D1 | One file with inline CSS, JS and photos | Separate files and an images folder | Cannot break paths on InfinityFree; one upload | Larger file (about 500 KB); harder to edit |
| D2 | Vanilla CSS and JS | Tailwind CDN | CDN is for prototypes and adds a third-party script; privacy | More CSS written by hand |
| D3 | Contact by click-to-reveal `mailto:` | Form service such as Formspree | No backend on free hosting; no visitor data sent to others | The visitor needs an email app |
| D4 | Keep the same section on screen after language change | Keep the same pixel position | Texts have different lengths in kk, ru, en | A little more code |
| D5 | Translations in a JavaScript object | Separate JSON files | No extra requests; works from `file://` | Page must have JavaScript (a noscript message is shown) |

## Sitemap
```
index.html
├── intro        (id hero, with About me)
├── education
├── subjects
├── projects     (id skills: languages, tutoring, projects note)
├── activities   (id life: hobbies, study trips, gallery)
├── plans        (id future)
├── contact
└── privacy
```

## Wireframes (text)
**Desktop:** Top bar with logo "AZ", menu links and KK / RU / EN. Hero: left text (hello, name, role, intro, three fact chips, two buttons), right portrait with pink-blue shadow. Below: About me, then each section with a heading and a pink underline. Education is a vertical timeline with small photos. Courses are cards in a grid. Activities end with a three-photo gallery.
**Mobile (375 px):** Top bar with logo, Menu button and the three language buttons; menu links drop down. Everything is one column; photos fit the width; cards stack.
**Look:** light blue background, pink accent, dark navy text, Georgia headings; dark theme follows the device setting.
