import csv, io, json, re, ssl, time, urllib.parse, urllib.request, urllib.error, zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from collections import Counter

OUT = Path("/Users/philip/.gemini/antigravity-cli/brain/ddc33485-adf0-44cd-a02a-526ad4fb2bf9/scratch/research-datasets/study6_extensions")
OUT.mkdir(parents=True, exist_ok=True)

ctx = ssl.create_default_context()
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

QUERIES = [
    ("ai assistant", "AI Sidebars & General Copilots"),
    ("chatgpt", "AI Sidebars & General Copilots"),
    ("gpt-4", "AI Sidebars & General Copilots"),
    ("claude ai", "AI Sidebars & General Copilots"),
    ("gemini ai", "AI Sidebars & General Copilots"),
    ("perplexity", "AI Search & Research Assistants"),
    ("deepseek", "AI Sidebars & General Copilots"),
    ("grok ai", "AI Sidebars & General Copilots"),
    ("ai sidebar", "AI Sidebars & General Copilots"),
    ("ai copilot", "AI Sidebars & General Copilots"),
    ("llm assistant", "AI Sidebars & General Copilots"),
    ("ai chat", "AI Sidebars & General Copilots"),
    ("openai", "AI Sidebars & General Copilots"),
    ("ai writer", "AI Writing, Grammar & Email"),
    ("ai writing assistant", "AI Writing, Grammar & Email"),
    ("ai email writer", "AI Writing, Grammar & Email"),
    ("gmail ai", "AI Writing, Grammar & Email"),
    ("ai grammar", "AI Writing, Grammar & Email"),
    ("ai paraphraser", "AI Writing, Grammar & Email"),
    ("ai rewriter", "AI Writing, Grammar & Email"),
    ("ai reply", "AI Writing, Grammar & Email"),
    ("ai linkedin", "AI Writing, Grammar & Email"),
    ("ai twitter", "AI Writing, Grammar & Email"),
    ("ai copywriting", "AI Writing, Grammar & Email"),
    ("ai summarizer", "AI Summarizers, Reading & YouTube"),
    ("article summarizer ai", "AI Summarizers, Reading & YouTube"),
    ("youtube ai summary", "AI Summarizers, Reading & YouTube"),
    ("youtube transcript ai", "AI Summarizers, Reading & YouTube"),
    ("ai webpage summary", "AI Summarizers, Reading & YouTube"),
    ("ai reader", "AI Summarizers, Reading & YouTube"),
    ("ai pdf", "AI PDF, Docs & Tab/Productivity"),
    ("chat with pdf ai", "AI PDF, Docs & Tab/Productivity"),
    ("ai document", "AI PDF, Docs & Tab/Productivity"),
    ("google docs ai", "AI PDF, Docs & Tab/Productivity"),
    ("google sheets ai", "AI PDF, Docs & Tab/Productivity"),
    ("notion ai", "AI PDF, Docs & Tab/Productivity"),
    ("ai notes", "AI PDF, Docs & Tab/Productivity"),
    ("ai tabs", "AI PDF, Docs & Tab/Productivity"),
    ("ai bookmarks", "AI PDF, Docs & Tab/Productivity"),
    ("ai meeting notes", "AI Meetings, Transcription & Voice"),
    ("google meet ai", "AI Meetings, Transcription & Voice"),
    ("zoom ai notes", "AI Meetings, Transcription & Voice"),
    ("ai transcription", "AI Meetings, Transcription & Voice"),
    ("ai voice", "AI Meetings, Transcription & Voice"),
    ("speech to text ai", "AI Meetings, Transcription & Voice"),
    ("text to speech ai", "AI Meetings, Transcription & Voice"),
    ("ai agent", "AI Browser Automation, Agents & Scraping"),
    ("browser agent", "AI Browser Automation, Agents & Scraping"),
    ("ai web automation", "AI Browser Automation, Agents & Scraping"),
    ("ai scraper", "AI Browser Automation, Agents & Scraping"),
    ("ai data extraction", "AI Browser Automation, Agents & Scraping"),
    ("ai workflow", "AI Browser Automation, Agents & Scraping"),
    ("ai form filler", "AI Browser Automation, Agents & Scraping"),
    ("ai sales", "AI Browser Automation, Agents & Scraping"),
    ("ai recruiter", "AI Browser Automation, Agents & Scraping"),
    ("ai crm", "AI Browser Automation, Agents & Scraping"),
    ("ai search", "AI Search & Research Assistants"),
    ("ai research", "AI Search & Research Assistants"),
    ("ai scholar", "AI Search & Research Assistants"),
    ("ai translator", "AI Translation & Language"),
    ("ai subtitles", "AI Translation & Language"),
    ("ai language learning", "AI Translation & Language"),
    ("ai coding", "AI Coding & Developer Tools"),
    ("ai code assistant", "AI Coding & Developer Tools"),
    ("github ai", "AI Coding & Developer Tools"),
    ("ai sql", "AI Coding & Developer Tools"),
    ("ai prompt", "AI Prompt & ChatGPT Utilities"),
    ("chatgpt export", "AI Prompt & ChatGPT Utilities"),
    ("chatgpt folders", "AI Prompt & ChatGPT Utilities"),
    ("ai detector", "AI Detection & Academic Tools"),
    ("ai humanizer", "AI Detection & Academic Tools"),
    ("ai homework", "AI Detection & Academic Tools"),
    ("ai math solver", "AI Detection & Academic Tools"),
    ("ai tutor", "AI Detection & Academic Tools"),
    ("ai image", "AI Creative, Image & Video"),
    ("ai video", "AI Creative, Image & Video"),
    ("ai screenshot", "AI Creative, Image & Video"),
]

# Read untouched original 120 seed extensions from chrome_ai_extensions_raw.json
existing = json.loads((OUT / "chrome_ai_extensions_raw.json").read_text())
seed_ids = {x["extension_id"]: x["category"] for x in existing}
print(f"Loaded {len(seed_ids)} verified seed extension IDs.", flush=True)

def fetch_text(url, timeout=12):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            return resp.status, resp.read(2_000_000).decode("utf-8", errors="ignore")
    except Exception:
        return 0, ""

ID_RE = re.compile(r'detail/[^/"\'\s<>]+/([a-p]{32})')
discovered = dict(seed_ids)

def search_cws(query_cat):
    q, default_cat = query_cat
    url = f"https://chromewebstore.google.com/search/{urllib.parse.quote(q)}"
    st, html = fetch_text(url, timeout=14)
    found = set(ID_RE.findall(html)) if st == 200 else set()
    found.update(re.findall(r'data-item-id="([a-p]{32})"', html))
    return q, default_cat, found

with ThreadPoolExecutor(max_workers=12) as ex:
    for q, default_cat, found in ex.map(search_cws, QUERIES):
        for eid in found:
            if eid not in discovered:
                discovered[eid] = default_cat

print(f"After {len(QUERIES)} CWS search queries: {len(discovered)} unique extension IDs.", flush=True)

AI_KEYWORDS = re.compile(
    r"\b(ai|gpt|chatgpt|claude|gemini|llm|copilot|openai|anthropic|perplexity|deepseek|mistral|ollama|"
    r"grammarly|quillbot|wordtune|jasper|harpa|monica|sider|merlin|maxai|liner|glasp|otter|fireflies|"
    r"tldv|tl;dv|fathom|tactiq|bardeen|magical|compose|summari[sz]|transcrib|paraphras|prompt|agent|assistant|"
    r"automate|automation|scraper|notion|hubspot|apollo|lusha|loom|scribe|krisp|readwise|elicit|"
    r"consensus|scispace|deepl|immersive translate|languagetool|prowritingaid|writer|copy\.ai|writesonic|"
    r"rytr|simplified|anyword|sudowrite|phind|you\.com|poe|midjourney|dalle|runway|elevenlabs|"
    r"heygen|synthesia|gamma|tome|mem|reflect|granola|superhuman|shortwave|sanebox|mixmax|yesware|"
    r"outreach|salesloft|gong|clari|clay|phantombuster|apify|browse ai|axiom|uipath|zapier|make\.com|"
    r"n8n|activepieces|lindy|gumloop|mindstudio|cursor|codeium|tabnine|sourcegraph|cody|grok|llama|qwen|"
    r"humaniz|plagiarism|homework|math solver|tutor|speechify|naturalreader|murf|rephrase|aiprm|webchatgpt|"
    r"voice control|eightify|gasp|wiseone|voila|compose ai|ryter|jasper|chathub|chatbox|openrouter)\b",
    re.I
)

CATEGORY_RULES = [
    ("AI Coding & Developer Tools", r"\b(code|coding|github|developer|devtool|vscode|leetcode|sql|json|debug|cody|codeium|tabnine|cursor|leetcode)\b"),
    ("AI Meetings, Transcription & Voice", r"\b(meeting|meet|zoom|teams|transcrib|transcript|voice|speech|dictat|whisper|otter|fireflies|tldv|fathom|tactiq|krisp|audio|record|speechify|naturalreader)\b"),
    ("AI Summarizers, Reading & YouTube", r"\b(youtube|summar|summary|tl;dr|tldr|article|read|reader|highlight|glasp|eightify|wiseone)\b"),
    ("AI Writing, Grammar & Email", r"\b(writ|grammar|email|gmail|outlook|mail|paraphras|spell|proofread|copywrit|linkedin|tweet|reply|compose|quillbot|wordtune|languagetool)\b"),
    ("AI Translation & Language", r"\b(translat|bilingual|subtitle|caption|language|deepl|dictionary|vocab)\b"),
    ("AI Browser Automation, Agents & Scraping", r"\b(agent|automat|scrap|rpa|workflow|sales|crm|lead|recruit|outreach|browser|fill|form|macro|extract|apollo|hubspot|bardeen|magical|axiom|browse)\b"),
    ("AI Search & Research Assistants", r"\b(search|research|scholar|paper|arxiv|citation|academic|perplexity|elicit|scispace|fact|web search)\b"),
    ("AI PDF, Docs & Tab/Productivity", r"\b(pdf|doc|docs|notion|obsidian|note|tab|bookmark|workspace|productivity|calendar|task|slide|sheet|excel|acrobat)\b"),
    ("AI Detection & Academic Tools", r"\b(detect|plagiar|humaniz|homework|math|quiz|study|tutor|exam|flashcard|solver)\b"),
    ("AI Creative, Image & Video", r"\b(image|photo|video|design|art|draw|avatar|midjourney|remove background|upscale|edit|screenshot)\b"),
    ("AI Prompt & ChatGPT Utilities", r"\b(prompt|export chat|folder|history|theme|chatgpt for|toolbox|superpower|aiprm|webchatgpt)\b"),
]

def classify_ext(name, desc, fallback_cat):
    txt = f"{name} {desc}".lower()
    for cat, pat in CATEGORY_RULES:
        if re.search(pat, txt, re.I):
            return cat
    return fallback_cat

def parse_users(html):
    # Pattern 1: >40M</span><span class="...">users</span> or >200K</span>... or >4,000</span>...
    m = re.search(r'>\s*([\d,.]+\s*[KMB]?\+?)\s*</span>\s*<span[^>]*>\s*users?\s*</span>', html, re.I)
    if not m:
        m = re.search(r'([\d,]+(?:\.\d+)?[KMB]?\+?)\s+users\b', html, re.I)
    if not m:
        return "", 0
    raw = m.group(1).strip().replace(" ", "")
    clean = raw.rstrip("+").replace(",", "").upper()
    mult = 1
    if clean.endswith("M"):
        mult = 1_000_000
        clean = clean[:-1]
    elif clean.endswith("K"):
        mult = 1_000
        clean = clean[:-1]
    elif clean.endswith("B"):
        mult = 1_000_000_000
        clean = clean[:-1]
    try:
        val = int(float(clean) * mult)
    except Exception:
        val = 0
    return f"{raw} users", val

# Phase 1: Fetch detail pages for initial wave + harvest related AI extensions (1-hop BFS!)
detail_cache = {}
related_candidates = {}

def fetch_detail(item):
    eid, fallback_cat = item
    detail_url = f"https://chromewebstore.google.com/detail/{eid}"
    st, html = fetch_text(detail_url, timeout=12)
    if st != 200 or not html:
        return eid, None, []
    title_m = re.search(r'<title>([^<]+)</title>', html)
    name = title_m.group(1).replace(" - Chrome Web Store", "").strip() if title_m else ""
    if not name or name.lower() == "chrome web store":
        return eid, None, []
    meta_m = re.search(r'<meta name="description" content="([^"]*)"', html)
    desc = meta_m.group(1) if meta_m else ""
    users_label, users_min = parse_users(html)
    canon_m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    store_url = canon_m.group(1) if canon_m else detail_url
    rel_ids = list(set(ID_RE.findall(html)))
    is_ai = (eid in seed_ids) or bool(AI_KEYWORDS.search(f"{name} {desc}"))
    meta = {
        "extension_id": eid,
        "name": name,
        "desc": desc,
        "fallback_cat": fallback_cat,
        "store_url": store_url,
        "users_label": users_label,
        "users_min": users_min,
        "is_ai": is_ai,
    }
    return eid, meta, rel_ids

t0 = time.time()
with ThreadPoolExecutor(max_workers=24) as ex:
    for eid, meta, rel_ids in ex.map(fetch_detail, list(discovered.items())):
        if meta:
            detail_cache[eid] = meta
            if meta["is_ai"]:
                for rid in rel_ids:
                    if rid not in discovered and rid not in related_candidates:
                        related_candidates[rid] = meta["fallback_cat"]

print(f"Wave 1 details done ({time.time()-t0:.1f}s): {len(detail_cache)} fetched, {len(related_candidates)} 1-hop related IDs found.", flush=True)

# Fetch 1-hop related details (cap at 1,200 extra so runtime stays ~2-3 min)
rel_items = list(related_candidates.items())[:1200]
with ThreadPoolExecutor(max_workers=24) as ex:
    for eid, meta, _ in ex.map(fetch_detail, rel_items):
        if meta:
            detail_cache[eid] = meta

# Filter to verified AI extensions with >= 1,000 users (or original verified seed)
eligible = [
    m for m in detail_cache.values()
    if m["is_ai"] and (m["extension_id"] in seed_ids or m["users_min"] >= 1000)
]
eligible.sort(key=lambda x: (-x["users_min"], x["name"].lower()))
print(f"Eligible AI extensions (>=1k users or seed): {len(eligible)}. Downloading live CRX3 manifests...", flush=True)

def audit_crx(meta):
    eid = meta["extension_id"]
    crx_url = f"https://clients2.google.com/service/update2/crx?response=redirect&prodversion=131.0&acceptformat=crx2,crx3&x=id%3D{eid}%26uc"
    try:
        req = urllib.request.Request(crx_url, headers={"User-Agent": HEADERS["User-Agent"]})
        with urllib.request.urlopen(req, timeout=18, context=ctx) as resp:
            data = resp.read(30_000_000)
        idx = data.find(b"PK\x03\x04")
        if idx == -1:
            return None
        zf = zipfile.ZipFile(io.BytesIO(data[idx:]))
        m = json.loads(zf.read("manifest.json").decode("utf-8", errors="ignore"))
    except Exception:
        return None

    perms = [p for p in (m.get("permissions") or []) if isinstance(p, str)]
    opt_perms = [p for p in (m.get("optional_permissions") or []) if isinstance(p, str)]
    host_perms = [p for p in (m.get("host_permissions") or []) if isinstance(p, str)]
    for p in perms:
        if "://" in p or p == "<all_urls>":
            host_perms.append(p)
    cs_matches = []
    for cs in (m.get("content_scripts") or []):
        if isinstance(cs, dict):
            for pat in (cs.get("matches") or []):
                if isinstance(pat, str) and pat not in cs_matches:
                    cs_matches.append(pat)

    all_host_patterns = set(host_perms + cs_matches)
    all_urls_pats = {"<all_urls>", "*://*/*", "http://*/*", "https://*/*", "*://*/*/*"}
    requests_all_urls = any(p in all_urls_pats for p in all_host_patterns)
    perm_set = set(perms)

    return {
        "extension_id": eid,
        "name": meta["name"],
        "category": classify_ext(meta["name"], meta["desc"], meta["fallback_cat"]),
        "store_url": meta["store_url"],
        "users_label": meta["users_label"] or "Unlisted",
        "users_min": meta["users_min"],
        "manifest_version": m.get("manifest_version"),
        "version": str(m.get("version") or ""),
        "permissions": perms,
        "optional_permissions": opt_perms,
        "host_permissions": sorted(set(host_perms)),
        "content_script_matches": cs_matches[:25],
        "requests_all_urls": requests_all_urls,
        "requests_cookies": "cookies" in perm_set,
        "requests_tabs": ("tabs" in perm_set or "activeTab" in perm_set),
        "requests_tabs_broad": "tabs" in perm_set,
        "requests_clipboard_read": "clipboardRead" in perm_set,
        "requests_scripting": "scripting" in perm_set,
        "requests_web_request": ("webRequest" in perm_set or "webRequestBlocking" in perm_set),
        "requests_history_or_bookmarks": ("history" in perm_set or "bookmarks" in perm_set),
        "requests_debugger": "debugger" in perm_set,
        "verified_date": "2026-12-16",
    }

rows = []
done = 0
with ThreadPoolExecutor(max_workers=24) as ex:
    futs = [ex.submit(audit_crx, m) for m in eligible]
    for fut in as_completed(futs):
        done += 1
        r = fut.result()
        if r is not None:
            rows.append(r)
        if done % 150 == 0:
            print(f"CRX progress: {done}/{len(eligible)} -> {len(rows)} parsed ({time.time()-t0:.1f}s)", flush=True)

rows.sort(key=lambda x: (-x["users_min"], x["name"].lower()))
n = len(rows)
print(f"DONE! Live CRX manifest audit of {n} Chrome AI extensions in {time.time()-t0:.1f}s", flush=True)

(OUT / "chrome_ai_extension_permissions_2026_12.json").write_text(json.dumps(rows, indent=2))
csv_fields = [
    "extension_id", "name", "category", "store_url", "users_label", "users_min",
    "manifest_version", "version", "requests_all_urls", "requests_cookies",
    "requests_tabs", "requests_tabs_broad", "requests_clipboard_read",
    "requests_scripting", "requests_web_request", "requests_history_or_bookmarks",
    "requests_debugger", "permissions", "host_permissions", "verified_date"
]
with open(OUT / "chrome_ai_extension_permissions_2026_12.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=csv_fields)
    w.writeheader()
    for r in rows:
        w.writerow({k: ("; ".join(r[k]) if isinstance(r[k], list) else r[k]) for k in csv_fields})

def tier_stats(subset):
    m = len(subset)
    if m == 0:
        return {}
    return {
        "n": m,
        "all_urls_pct": round(100 * sum(1 for r in subset if r["requests_all_urls"]) / m, 1),
        "scripting_pct": round(100 * sum(1 for r in subset if r["requests_scripting"]) / m, 1),
        "tabs_broad_pct": round(100 * sum(1 for r in subset if r["requests_tabs_broad"]) / m, 1),
        "cookies_pct": round(100 * sum(1 for r in subset if r["requests_cookies"]) / m, 1),
        "web_request_pct": round(100 * sum(1 for r in subset if r["requests_web_request"]) / m, 1),
        "clipboard_read_pct": round(100 * sum(1 for r in subset if r["requests_clipboard_read"]) / m, 1),
        "debugger_pct": round(100 * sum(1 for r in subset if r["requests_debugger"]) / m, 1),
    }

summary = {
    "snapshot_date": "2026-12-16",
    "total_extensions": n,
    "combined_users_min": sum(r["users_min"] for r in rows),
    "manifest_version_counts": dict(Counter(r["manifest_version"] for r in rows)),
    "category_counts": dict(Counter(r["category"] for r in rows).most_common()),
    "permission_counts": {
        "requests_all_urls": sum(1 for r in rows if r["requests_all_urls"]),
        "requests_scripting": sum(1 for r in rows if r["requests_scripting"]),
        "requests_tabs_or_activeTab": sum(1 for r in rows if r["requests_tabs"]),
        "requests_tabs_broad": sum(1 for r in rows if r["requests_tabs_broad"]),
        "requests_cookies": sum(1 for r in rows if r["requests_cookies"]),
        "requests_web_request": sum(1 for r in rows if r["requests_web_request"]),
        "requests_history_or_bookmarks": sum(1 for r in rows if r["requests_history_or_bookmarks"]),
        "requests_clipboard_read": sum(1 for r in rows if r["requests_clipboard_read"]),
        "requests_debugger": sum(1 for r in rows if r["requests_debugger"]),
    },
    "permission_pcts": {
        "requests_all_urls": round(100 * sum(1 for r in rows if r["requests_all_urls"]) / n, 1),
        "requests_scripting": round(100 * sum(1 for r in rows if r["requests_scripting"]) / n, 1),
        "requests_tabs_broad": round(100 * sum(1 for r in rows if r["requests_tabs_broad"]) / n, 1),
        "requests_cookies": round(100 * sum(1 for r in rows if r["requests_cookies"]) / n, 1),
        "requests_web_request": round(100 * sum(1 for r in rows if r["requests_web_request"]) / n, 1),
        "requests_history_or_bookmarks": round(100 * sum(1 for r in rows if r["requests_history_or_bookmarks"]) / n, 1),
        "requests_clipboard_read": round(100 * sum(1 for r in rows if r["requests_clipboard_read"]) / n, 1),
        "requests_debugger": round(100 * sum(1 for r in rows if r["requests_debugger"]) / n, 1),
    },
    "install_tiers": {
        "1m_plus": tier_stats([r for r in rows if r["users_min"] >= 1_000_000]),
        "100k_to_999k": tier_stats([r for r in rows if 100_000 <= r["users_min"] < 1_000_000]),
        "10k_to_99k": tier_stats([r for r in rows if 10_000 <= r["users_min"] < 100_000]),
        "1k_to_9k": tier_stats([r for r in rows if r["users_min"] < 10_000]),
    },
}
(OUT / "summary.json").write_text(json.dumps(summary, indent=2))
print(json.dumps(summary, indent=2), flush=True)
