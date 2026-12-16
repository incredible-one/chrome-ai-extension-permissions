# What access do AI extensions request in Chrome? (Dec 2026 Snapshot)

Browser extensions have become one of the fastest ways people bring AI into email, documents, and web apps. Every extension ships with a `manifest.json` file declaring the exact browser permissions it asks Chrome for at install time. To see how broad those permissions actually are across the category, we downloaded the live public CRX packages of **120 popular AI Chrome extensions** (representing **540.7 million+ combined published installs** across eight categories) and parsed their `manifest.json` files directly on December 16, 2026.

**Interactive paper, figures & searchable appendix:** https://www.incredible.one/research/chrome-ai-extension-permissions

## Summary of findings (n = 120 extensions, 100% Manifest V3)

- **Seven in ten (70.0%) request install-time access across all websites.** Eighty-four of 120 extensions declare a wildcard all-sites pattern (`<all_urls>`, `*://*/*`, `http://*/*`, or `https://*/*`) in required host permissions (68) or content-script match rules (16 more).
- **Page scripting and tab visibility are the norm.** Eighty-three extensions (69.2%) request Chrome's `scripting` permission and 70 (58.3%) request `tabs` access (60 declare both a broad URL pattern and `scripting`).
- **One in three (34.2%) requests `cookies` at install time, with sharp category swings.** Forty-one extensions declare required `cookies` access. That share climbs to **57%** (8 of 14) in AI Sales, LinkedIn & CRM Helpers and **47%** (8 of 17) in AI Writing, Grammar & Email tools, compared with **17%** (3 of 18) in AI Sidebars & General Assistants and **17%** (2 of 12) in Translation, Reading & Voice tools.
- **High-privilege permissions appear in a smaller subset.** Twenty-two extensions (18.3%) request `webRequest`, 8 (6.7%) request `clipboardRead`, 8 (6.7%) request Chrome's `debugger` API, and 2 (1.7%) request `history` or `bookmarks` as required permissions (optional permissions are recorded separately in the dataset).

| Required install-time permission | Extensions (n = 120) | Share |
|---|---:|---:|
| All URLs (`<all_urls>` / `http(s)://*/*`) | 84 | 70.0% |
| `scripting` | 83 | 69.2% |
| `tabs` | 70 | 58.3% |
| `cookies` | 41 | 34.2% |
| `webRequest` | 22 | 18.3% |
| `clipboardRead` | 8 | 6.7% |
| `debugger` | 8 | 6.7% |
| `history` or `bookmarks` | 2 | 1.7% |

## Files & verification

- `data/chrome_ai_extension_permissions_2026_12.csv` and `.json`: all 120 extensions in alphabetical order, with exact required and optional manifest permissions, host patterns, Chrome Web Store URLs, and published user counts.
- `summary.json` and `scripts/summarize.py`: overall and per-category counts.

Each extension is weighted equally in the percentages (published install counts are skewed heavily by a few large PDF and productivity tools totaling over 382 million installs). Manifest declarations measure what an extension requests at install time rather than runtime browsing behavior.

---

## About this snapshot

- **Snapshot date:** December 16, 2026 (point-in-time archival snapshot).
- **Disclaimer:** Every field was measured from publicly accessible primary sources on December 16, 2026. Vendor policies, certifications, pricing, `robots.txt` rules, and extension manifests change over time; check the linked official URLs for current terms.
- **License:** Data under **CC-BY-4.0**, verification scripts under **MIT** (see `LICENSE`).
- **Publisher:** Published as open research by [Incredible](https://www.incredible.one/) (Norditech AB, Sweden), a desktop AI agent for Mac and Windows with SOC 2 Type II and ISO 27001 certification and a 7-day free trial.

