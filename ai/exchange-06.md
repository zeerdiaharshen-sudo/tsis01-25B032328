---
id: 6
date: 2026-12-06
tool: Claude (claude.ai chat)
model: Claude Sonnet 5.5
stage: testing
---

## Prompt summary
Add automated-check markers and restructure documents to the course template.

## Exact prompt
~~~text
老师刚刚发了官方的《TSIS #01 Submission Guide》和仓库模板结构，网站必须包含自动化脚本检查的专用 HTML 属性，文档也必须拆分成模板里的固定目录和 CSV/JSON 格式！

请你严格按照官方模板，直接帮我把刚才的网站和报告重构成以下标准成品（不要省略任何字段或内容）：

### 1. 网站代码重构（放入 `src/index.html`，带自动化测试标记）
请更新我的 `index.html`，**必须严格包含以下所有自动化脚本检查标记（少一个脚本都会报错）**：
- 语言切换按钮必须带属性：`data-testid="lang-kk"`、`data-testid="lang-ru"`、`data-testid="lang-en"`（如果手机端收在折叠菜单里，菜单按钮必须带 `data-testid="menu"`）。
- 点击切换语言时，必须同步修改 `<html lang="kk">` / `<html lang="ru">` / `<html lang="en">`[cite: 60]。
- 页面 8 个内容区块必须分别加上 `data-section` 属性，值严格为：`intro`、`education`、`subjects`、`activities`、`projects`、`plans`、`contact`、`privacy`（例如 `<section data-section="education">`）。
- 必须包含 `<meta charset="utf-8">`、`<meta name="viewport" ...>`、有意义的 `<title>`，所有 `<img>` 必须有 `alt` 属性，375px 手机宽度下无横向滚动条，无任何 `http://` 链接。

（以下第 2–5 部分要求生成：submission.json、LICENSES.md、README.md、AGENTS.md；docs/ 下的 requirements.csv、tests.csv、01–08 文档与 Mermaid 图；ai/ 下 6 份交互记录；submission/ 下 02_Source.txt 与 04_Demo.txt。）
~~~

[Shortened: the original message continued with the detailed lists for sections 2 to 5. The part in brackets above summarizes them. Paste the full original message from the chat here before submitting.]

## Complete response
[The complete response was not preserved. The original chat could not be found on 2026-12-06, and the assistant cannot reproduce its earlier replies word for word. The exact prompt above is the author's real prompt. The sections below (Output used, Problems found, Changes made, Verification) are summaries written from the author's project notes, not quotes, and could not be checked against the original reply.]

## Output used
`src/index.html` with markers, tests, CSV and Markdown documents.

## Problems found
Two real failures: a photo and a Russian heading overflowed at 320–375 px (T14); T04 failed because of the test tool, not the page. The assistant has not seen the official Guide, so field names follow only what the author pasted.

## Changes made
Fixed CSS (AR-05); changed T04 to a real mouse click; kept manual tests PENDING; checkpoints left blank.

## Verification sources
`tests/run_tests.py`: 17 of 17 PASS on 2026-12-06; `tests/results.json`.
