#!/usr/bin/env python3
"""AI clicks per content type, from two Google Search Console page exports.

Inputs (CSV, as exported from the GSC UI, or JSON rows from the API):
  --ai   pages from Performance > "Search generative AI features"
         (API: searchAnalytics.query with scope=generativeAi, dimensions=[page])
  --all  pages from the standard Performance report, same period and filters

Classic = all - AI (GSC counts AI clicks inside the standard report).

Content types are assigned by the first matching regex in a rules file
(JSON list of [type, regex]); see DEFAULT_RULES. Tune them to your site's URL
structure before you trust the output.

Usage:
  python scripts/ai_clicks_by_content_type.py --ai ai_pages.csv --all all_pages.csv
  python scripts/ai_clicks_by_content_type.py --ai ai.csv --all all.csv --rules my_rules.json --detail "Template"
"""
import argparse, csv, json, re, sys
from collections import defaultdict

DEFAULT_RULES = [
    ["Knowledge base / support", r"//(help|support|docs|knowledge|academy)\.|/(help|support|knowledge-base|docs)/"],
    ["Comparison / alternative", r"alternativ|-vs-|versus|compar|vergelijk|vergleich|/best-|/beste-"],
    ["Customer story", r"/(customers?|case-stud(y|ies)|klanten|kunden|clientes|referen)"],
    ["Own data / benchmark", r"benchmark|report|research|onderzoek|studie"],
    ["Template / lead magnet", r"template|voorbeeld|vorlage|modelo|checklist|calculator|/download|/free-|gratis"],
    ["Industry page", r"/(industries|sectors|branches|branchen|setores)/"],
    ["Blog / explainer", r"//blog\.|/blog/"],
    ["Brand / navigation", r"^https?://[^/]+/?([a-z]{2}(-[a-z]{2})?/?)?$|/(pricing|prices?|contact|about|careers|demo)(/|$)"],
    ["Feature / solution", r".*"],
]

def load(path):
    """Return {url: (clicks, impressions)} from a GSC CSV export or API JSON."""
    out = {}
    if path.endswith(".json"):
        rows = json.load(open(path, encoding="utf-8"))
        rows = rows.get("rows", rows) if isinstance(rows, dict) else rows
        for r in rows:
            out[r["keys"][0]] = (float(r["clicks"]), float(r["impressions"]))
        return out
    with open(path, encoding="utf-8-sig", newline="") as f:
        rd = csv.reader(f)
        head = [h.strip().lower() for h in next(rd)]
        ci = next(i for i, h in enumerate(head) if h.startswith("click") or h.startswith("klik"))
        ii = next(i for i, h in enumerate(head) if h.startswith("impr") or h.startswith("vertoning"))
        for row in rd:
            if not row or not row[0].startswith("http"):
                continue
            num = lambda s: float(s.replace(".", "").replace(",", "") or 0) if s else 0.0
            out[row[0]] = (num(row[ci]), num(row[ii]))
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ai", required=True)
    ap.add_argument("--all", required=True)
    ap.add_argument("--rules", help="JSON list of [type, regex]; first match wins")
    ap.add_argument("--detail", help="print the pages of content types containing this text")
    a = ap.parse_args()
    rules = json.load(open(a.rules, encoding="utf-8")) if a.rules else DEFAULT_RULES
    rules = [(t, re.compile(rx, re.I)) for t, rx in rules]
    classify = lambda u: next((t for t, rx in rules if rx.search(u)), "Unclassified")

    ai, al = load(a.ai), load(a.all)
    T = defaultdict(lambda: defaultdict(float))
    pages = []
    for u in set(ai) | set(al):
        ac, ai_ = ai.get(u, (0, 0))
        tc, ti = al.get(u, (ac, ai_))
        t = classify(u)
        c = T[t]
        c["pages"] += 1; c["ai_pages"] += ai_ > 0
        c["ai_c"] += ac; c["ai_i"] += ai_; c["all_c"] += tc; c["all_i"] += ti
        pages.append((t, u, ac, ai_, tc, ti))

    tot = sum(c["ai_c"] for c in T.values()) or 1
    pct = lambda n, d: f"{100 * n / d:.2f}%" if d else "-"
    print(f"{'content type':28}{'pages':>7}{'w/ AI':>7}{'AI clicks':>10}{'share':>7}{'AI impr':>9}{'AI CTR':>8}{'classic CTR':>12}{'AI cl/page':>11}")
    for t, c in sorted(T.items(), key=lambda x: -x[1]["ai_c"]):
        kc, ki = c["all_c"] - c["ai_c"], c["all_i"] - c["ai_i"]
        print(f"{t[:28]:28}{int(c['pages']):>7}{int(c['ai_pages']):>7}{int(c['ai_c']):>10}{100*c['ai_c']/tot:>6.0f}%"
              f"{int(c['ai_i']):>9}{pct(c['ai_c'], c['ai_i']):>8}{pct(kc, ki):>12}{c['ai_c']/max(c['ai_pages'],1):>11.2f}")
    print("\nRead AI CTR together with AI clicks per page: a type with a high CTR but few"
          "\nimpressions is under-discovered, not under-performing. Check it in the classic report too.")
    if a.detail:
        print(f"\nPages in types matching '{a.detail}' (AI clicks, AI impr | all clicks, all impr):")
        for t, u, ac, ai_, tc, ti in sorted((p for p in pages if a.detail.lower() in p[0].lower()), key=lambda p: (-p[2], -p[3])):
            print(f"  {int(ac):>5} {int(ai_):>7} | {int(tc):>6} {int(ti):>8}  {t[:20]:20} {u}")

if __name__ == "__main__":
    sys.exit(main())
