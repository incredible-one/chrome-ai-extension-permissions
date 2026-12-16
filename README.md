# What Permissions Do Popular AI Chrome Extensions Request? (Dec 2026 Snapshot)

An open, primary-source manifest audit of **120 popular AI Chrome extensions** representing **540,707,000+ combined published installs**, parsed directly from live public Chrome Web Store CRX `manifest.json` packages on **December 16, 2026**.

**Interactive report, charts & searchable appendix:** https://www.incredible.one/research/chrome-ai-extension-permissions

## Key aggregate findings (n = 120 extensions, required install-time declarations)

- **70.0% (84 / 120)** request install-time host access to **all websites** (`<all_urls>`, `http://*/*`, `https://*/*`, or `*://*/*`).
- **69.2% (83 / 120)** declare the **`scripting`** permission (injecting scripts into pages).
- **58.3% (70 / 120)** declare **`tabs`** access.
- **34.2% (41 / 120)** declare **`cookies`** access.
- **18.3% (22 / 120)** declare **`webRequest`**, **6.7% (8 / 120)** declare **`clipboardRead`**, and **6.7% (8 / 120)** declare Chrome's **`debugger`** API.
- **100% (120 / 120)** ship on **Manifest V3**.

### Breakdown by category

| Category | Audited | All URLs | `scripting` | `cookies` | `tabs` |
|---|---:|---:|---:|---:|---:|
| AI Writing, Grammar & Email | 17 | 15/17 (88%) | 12/17 (71%) | 8/17 (47%) | 10/17 (59%) |
| AI Sidebars & General Assistants | 18 | 14/18 (78%) | 13/18 (72%) | 3/18 (17%) | 11/18 (61%) |
| AI Meeting, Video & YouTube Summarizers | 17 | 12/17 (71%) | 9/17 (53%) | 6/17 (35%) | 8/17 (47%) |
| AI Browser Automation, Agents & Scraping | 16 | 11/16 (69%) | 15/16 (94%) | 5/16 (31%) | 14/16 (88%) |
| AI Translation, Reading & Voice | 12 | 8/12 (67%) | 8/12 (67%) | 2/12 (17%) | 5/12 (42%) |
| AI Coding, Developer & Research | 13 | 8/13 (62%) | 9/13 (69%) | 4/13 (31%) | 6/13 (46%) |
| AI PDF, Docs & Tab/Productivity | 13 | 8/13 (62%) | 9/13 (69%) | 5/13 (38%) | 6/13 (46%) |
| AI Sales, LinkedIn & CRM Helpers | 14 | 8/14 (57%) | 8/14 (57%) | 8/14 (57%) | 10/14 (71%) |

## Files

- `data/chrome_ai_extension_permissions_2026_12.csv` & `.json` — Full 120-extension alphabetical dataset parsed directly from live CRX `manifest.json`
- `summary.json` — Overall and per-category counts
- `scripts/summarize.py` — Reproducible verification script

---

## About this snapshot

- **Snapshot date:** December 16, 2026 (point-in-time archival snapshot).
- **Disclaimer:** All fields were measured directly from publicly accessible files (`robots.txt`, `llms.txt`, and public Chrome Web Store CRX `manifest.json` packages) on December 16, 2026. Site rules and extension manifests change over time; inspect the live source URL for current state.
- **License:** Data under **CC-BY-4.0**, verification scripts under **MIT** (see `LICENSE`).
- **Publisher:** Published as open research by [Incredible](https://www.incredible.one/) (Norditech AB, Sweden), a desktop AI agent for Mac and Windows (SOC 2 Type II, ISO 27001, 7-day free trial).

