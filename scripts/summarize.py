#!/usr/bin/env python3
import json
from pathlib import Path

rows = json.loads((Path(__file__).resolve().parents[1] / "data/chrome_ai_extension_permissions_2026_12.json").read_text())
n = len(rows)
print(f"Extensions: {n} | Combined users_min: {sum(r['users_min'] or 0 for r in rows):,}")
for k in ["requests_all_urls", "requests_scripting", "requests_tabs", "requests_cookies", "requests_web_request", "requests_clipboard_read", "requests_debugger", "requests_history_or_bookmarks"]:
    c = sum(1 for r in rows if r[k])
    print(f"  {k:30s}: {c:3d}/{n} ({c/n*100:.1f}%)")
