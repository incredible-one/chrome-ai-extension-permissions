# Chrome AI Extension Permissions Audit (December 2026 Snapshot)

Direct CRX3 `manifest.json` audit of **780 Chrome AI extensions** covering **556,431,000+ combined published installs** across 12 workflow categories (collected live from Google's public Chrome Web Store CRX endpoint on December 16, 2026).

Full interactive report and downloadable figures: https://www.incredible.one/research/chrome-ai-extension-permissions

## Key Aggregate Findings (n = 780)

- **Install-time permission rates (100% Manifest V3):**
  - `scripting`: **404 / 780 (51.8%)**
  - All websites (`<all_urls>`, `*://*/*`, `http://*/*`, or `https://*/*`): **402 / 780 (51.5%)** (322 in `host_permissions`, 80 via `content_scripts.matches`; 261 declare both all-URLs and `scripting`)
  - Broad `tabs`: **342 / 780 (43.8%)**
  - `cookies`: **125 / 780 (16.0%)** (89 combined with all-URLs)
  - `webRequest`: **80 / 780 (10.3%)**
  - Chrome `debugger` API: **45 / 780 (5.8%)**
  - `clipboardRead`: **26 / 780 (3.3%)**
  - `history` or `bookmarks`: **12 / 780 (1.5%)**
- **Popular 1M+ extensions request far broader access than smaller ones:**
  - **1M+ users (n = 30):** 76.7% all-URLs, 76.7% `scripting`, **33.3% `cookies`**, **26.7% `webRequest`**, 10.0% `debugger`
  - **100k to 999k (n = 102):** 67.6% all-URLs, 27.5% `cookies`, 17.6% `webRequest`, 8.8% `debugger`
  - **10k to 99k (n = 258):** 51.6% all-URLs, 18.6% `cookies`, 12.0% `webRequest`, 5.8% `debugger`
  - **1k to 9k (n = 390):** 45.4% all-URLs, 46.7% `scripting`, **10.0% `cookies`** (3.3x lower than 1M+), **5.9% `webRequest`** (4.5x lower), 4.6% `debugger`

## Files

- `data/chrome_ai_extension_permissions_2026_12.csv` (all 780 extensions)
- `data/chrome_ai_extension_permissions_2026_12.json`
- `data/summary.json`
- `scripts/mine_extensions_scale.py`

## Scope and License

Point-in-time archival snapshot taken December 16, 2026 from public Chrome Web Store pages and public CRX3 binaries (zero internal Incredible user data).

Dataset licensed under **CC-BY-4.0**; scripts under **MIT** (attribution to Incredible, https://www.incredible.one/research/chrome-ai-extension-permissions).
