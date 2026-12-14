#!/usr/bin/env python3
"""Brand agent numbers and checks. Every check that can be decided in code is decided here; the agent never judges a hex, a font or a spelling itself.

  brand.py --which D                       -> {"run": bool, "month": "YYYY-MM", "review": date}  (Friday before the fourth Monday)
  brand.py lint --file F [--kind text|code] [--label NAME]
                                           -> JSON findings for one text or HTML/CSS/SVG file (name spelling, off-palette hex, fonts, text colour, retired words)
  brand.py tokens --file DESIGN_SYSTEM_TEXT
                                           -> palette hexes in the Design System text that the snapshot lacks, and snapshot hexes it no longer shows
  brand.py report --findings F.json --asof D --month YYYY-MM --out DIR
                                           -> ranks findings (reach x severity) and writes slack/00_parent.txt, slack/10_findings.txt, brand.json

A finding needs: surface, item, issue, kind, source, value, asof. Findings without all of them are left out and counted (evidence rule).
"""
import argparse, datetime as dt, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RULES = json.load(open(os.path.join(HERE, "..", "references", "brand_rules.json")))
PAL = {v.upper() for v in RULES["palette"].values()}
REACH = {"website": 5, "linkedin": 4, "sales": 3, "product": 3, "customer": 3, "internal": 1}
SEV = {"name": 3, "logo": 3, "palette": 3, "text-colour": 3, "font": 2, "retired": 3, "voice": 2, "outdated": 2}
REQ = ("surface", "item", "issue", "kind", "source", "value", "asof")
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def nth_monday(y, m, n):
    d = dt.date(y, m, 1); d += dt.timedelta(days=(0 - d.weekday()) % 7); return d + dt.timedelta(weeks=n - 1)


def which(d):
    mon = nth_monday(d.year, d.month, 4)
    if d != mon - dt.timedelta(days=3): return {"run": False}
    first = mon.replace(day=1) - dt.timedelta(days=1)
    return {"run": True, "month": f"{first.year}-{first.month:02d}", "review": mon.isoformat()}


def hexes(t):
    out = []
    for h in re.findall(r"#(?:[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b", t):
        h = h.upper()
        if len(h) == 4: h = "#" + "".join(c * 2 for c in h[1:])
        out.append(h)
    return out


def lint(text, kind, label):
    f = []
    # name: wrong spellings outside URLs, emails, handles and hashtags
    for bad in RULES["name"]["wrong_spellings"]:
        for m in re.finditer(re.escape(bad), text):
            pre, post = text[max(0, m.start() - 1):m.start()], text[m.end():m.end() + 4]
            if pre in "@/#._-" or post.lower().startswith((".com", ".net", ".org")): continue
            if bad == "achieveit" and re.match(r"[A-Za-z]", text[m.end():m.end() + 1] or " "): continue
            ctx = text[max(0, m.start() - 25):m.end() + 25].replace("\n", " ")
            f.append({"kind": "name", "issue": f"'{bad}' written instead of AchieveIt", "value": f"...{ctx}..."})
    for w in RULES["retired"]["words"] + RULES["retired"]["phrases"]:
        if re.search(rf"\b{re.escape(w)}\b", text, re.I):
            if kind == "code" or w in RULES["retired"]["phrases"]:
                f.append({"kind": "retired", "issue": f"retired brand element '{w}' appears", "value": w})
    if kind == "code":
        off = sorted({h for h in hexes(text) if h not in PAL})
        if off: f.append({"kind": "palette", "issue": f"{len(off)} colour(s) outside the palette", "value": ", ".join(off[:8])})
        for m in re.finditer(r"(?<![-\w])color\s*:\s*(#[0-9A-Fa-f]{6})", text):
            if m.group(1).upper() in RULES["text_never"]:
                f.append({"kind": "text-colour", "issue": "text set in a green or mint (text is never green)", "value": m.group(0)})
        fams = set()
        for m in re.finditer(r"font-family\s*:\s*([^;}\"]+)", text):
            for fam in m.group(1).split(","):
                fam = fam.strip().strip("'\"")
                if fam: fams.add(fam)
        ok = {RULES["fonts"]["marketing"], RULES["fonts"]["product_ui"], *RULES["fonts"]["allowed_fallbacks"]}
        bad = sorted(x for x in fams if x not in ok)
        if bad: f.append({"kind": "font", "issue": "font outside Poppins and Roboto", "value": ", ".join(bad[:6])})
        for m in re.finditer(r"border-radius\s*:\s*(\d+)px", text):
            if int(m.group(1)) >= 100:
                f.append({"kind": "palette", "issue": "pill or fully rounded corners (corners are tight)", "value": m.group(0)}); break
    for x in f: x["label"] = label
    return f


def tokens(text):
    found = set(hexes(text))
    return {"new_in_design_system": sorted(found - PAL - {"#000000"}), "snapshot_not_shown": sorted(PAL - found), "snapshot_date": RULES["snapshot_date"]}


def score(x):
    return REACH.get(x["surface"], 1) * SEV.get(x["kind"], 1)


def report(a):
    F = json.load(open(a.findings))
    ok = [x for x in F if all(x.get(k) for k in REQ)]
    left = len(F) - len(ok)
    seen, rows = set(), []
    for x in sorted(ok, key=lambda x: (-score(x), x["surface"], x["item"])):
        key = (x["surface"], x["item"], x["kind"])
        if key in seen: continue
        seen.add(key); x["score"] = score(x); rows.append(x)
    y, m = (int(v) for v in a.month.split("-"))
    os.makedirs(os.path.join(a.out, "slack"), exist_ok=True)
    def line(i, x):
        link = f"<{x['url']}|{x['item']}>" if x.get("url") else x["item"]
        fix = x.get("suggested") or "Amanda to update it to the current Design System"
        return (f"• {i}. [{x['surface']}] {link}: {x['issue']} ({x['value']}; {x['source']}, as of {x['asof']}). Suggested: {fix}")
    cov = a.coverage or ""
    head = (f":art: *Brand, {MONTHS[m-1]}* (as of {a.asof}; Design System snapshot {RULES['snapshot_date']}; nothing was changed anywhere)\n"
            + (f"{len(rows)} thing{'s' if len(rows) != 1 else ''} out of date or off brand, ranked by how many people see it and how wrong it is. Top five:\n" if rows else "Nothing found on the surfaces checked.\n")
            + "\n".join(line(i + 1, x) for i, x in enumerate(rows[:5])))
    det = []
    if len(rows) > 5:
        det.append("*The rest, in order*\n" + "\n".join(line(i + 6, x) for i, x in enumerate(rows[5:25])))
        if len(rows) > 25: det.append(f"…and {len(rows) - 25} more in brand.json.")
    det.append("*Checked*\n" + (cov or "Surfaces checked are listed in the run line.") + (f"\n{left} finding(s) left out because they lacked a source, record, value or date." if left else ""))
    open(os.path.join(a.out, "slack", "00_parent.txt"), "w").write(head + "\n")
    open(os.path.join(a.out, "slack", "10_findings.txt"), "w").write("\n\n".join(det) + "\n")
    json.dump({"month": a.month, "asof": a.asof, "findings": rows, "left_out_no_evidence": left}, open(os.path.join(a.out, "brand.json"), "w"), indent=1)
    print(json.dumps({"findings": len(rows), "left_out": left, "top": rows[0]["item"] if rows else None}))


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--which":
        print(json.dumps(which(dt.date.fromisoformat(sys.argv[2])))); return
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["lint", "tokens", "report"])
    for x in ("file", "kind", "label", "findings", "asof", "month", "out", "coverage"): ap.add_argument("--" + x)
    a = ap.parse_args()
    if a.cmd == "lint":
        print(json.dumps(lint(open(a.file, encoding="utf-8", errors="replace").read(), a.kind or "text", a.label or os.path.basename(a.file)), indent=1))
    elif a.cmd == "tokens":
        print(json.dumps(tokens(open(a.file, encoding="utf-8", errors="replace").read()), indent=1))
    else:
        report(a)


if __name__ == "__main__":
    main()
