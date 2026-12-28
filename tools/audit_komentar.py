#!/usr/bin/env python3
"""Audit kvality komentáře po paragrafech (Open Commentary).

Použití: python3 tools/audit_komentar.py <repo> [--json out.json] [--csv out.csv] [--baseline REWRITE/baseline.json]

Pro každý nadpis „### § N — …“ v kapitolových souborech měří:
- words: počet slov oddílu
- plne_zneni: oddíl obsahuje doslovné znění (blockquote s „(1)“ nebo celou větou zákona)
- duvodova: obsahuje pasáž důvodové zprávy
- judikatura: počet spisových značek v oddílu
- ecli: počet ECLI
- F/G/H: přítomnost sekcí Kazuistika / Protiargumenty / Praktický závěr
- karty: kolik citovaných sp. zn. má kartu ve složce judikatura/
"""
import json, re, sys, statistics, csv
from pathlib import Path

SPZN = re.compile(r"\b(?:\d{1,2} ?(?:Tdo|Tz|To|Tvo|Tcu|Tul|Cdo|Odo|ICdo|NSCR|Cmo|Tdu)|Tpjn|Cpjn|[IV]{1,3}\. ?ÚS|Pl\. ?ÚS(?:-st\.)?|\d{1,2} ?(?:As|Afs|Ads|Azs|Ans|Aps|Ars|Ao|Afs))\s?\d+/\d{2,4}")
ECLI = re.compile(r"ECLI:CZ:[A-Z]+:\d{4}:[0-9A-Z.\-]+")
HEAD = re.compile(r"^(#{2,4}) .*?§\s?(\d+[a-z]?)\b(?!\s*[—–-]\s*§)(?!—)")


def norm(s):
    return re.sub(r"\s+", " ", s).replace("Ú S", "ÚS").strip()


def cards(repo: Path):
    have = set()
    for p in (repo / "judikatura").rglob("*.md") if (repo / "judikatura").exists() else []:
        t = p.read_text(errors="ignore")[:600]
        for m in SPZN.finditer(t):
            have.add(norm(m.group(0)))
    return have


def sections(repo: Path):
    files = sorted(p for p in repo.glob("[0-9][0-9]-*.md"))
    for f in files:
        lines = f.read_text(errors="ignore").splitlines()
        cur, buf = None, []
        for ln in lines:
            m = HEAD.match(ln)
            # nadpis konkrétního paragrafu, ne rozsahu „§ 205 — § 232“
            if m and not re.search(r"§\s?\d+[a-z]?\s*[—–-]+\s*§?\s?\d", ln):
                if cur:
                    yield f.name, cur, "\n".join(buf)
                cur, buf = m.group(2), [ln]
            elif cur:
                if re.match(r"^#{1,2} ", ln):  # nová hlava/díl ukončí oddíl
                    yield f.name, cur, "\n".join(buf)
                    cur, buf = None, []
                else:
                    buf.append(ln)
        if cur:
            yield f.name, cur, "\n".join(buf)


def audit(repo: Path):
    have = cards(repo)
    rows = []
    for fname, par, txt in sections(repo):
        sp = {norm(m.group(0)) for m in SPZN.finditer(txt)}
        # citace uvnitř doslovně citovaných pasáží (řádky začínající „>“) nejsou vlastní citace komentáře
        own = "\n".join(l for l in txt.split("\n") if not l.lstrip().startswith(">"))
        sp_own = {norm(m.group(0)) for m in SPZN.finditer(own)}
        rows.append({
            "soubor": fname, "par": par,
            "words": len(txt.split()),
            "plne_zneni": bool(re.search(r"^> ?\(1\)|^> [A-ZČŘŠŽÚ][^\n]{40,}\.$", txt, re.M)),
            "duvodova": "ůvodová zpráva" in txt or "Důvodová zpráva" in txt,
            "judikatura": len(sp),
            "ecli": len(set(ECLI.findall(txt))),
            "F": bool(re.search(r"^#+ F\. ", txt, re.M)),
            "G": bool(re.search(r"^#+ G\. ", txt, re.M)),
            "H": bool(re.search(r"^#+ H\. ", txt, re.M)),
            "bez_karty": sorted(s for s in sp_own if s not in have),
        })
    return rows, have


def summary(name, rows, have):
    n = len(rows) or 1
    uniq = {r["par"] for r in rows}
    pct = lambda k: round(100 * sum(1 for r in rows if r[k]) / n)
    w = [r["words"] for r in rows] or [0]
    return {
        "repo": name, "oddilu_§": len(rows), "unikatnich_§": len(uniq),
        "median_slov": int(statistics.median(w)),
        "%_plne_zneni": pct("plne_zneni"), "%_duvodova": pct("duvodova"),
        "%_s_judikaturou": round(100 * sum(1 for r in rows if r["judikatura"]) / n),
        "%_F": pct("F"), "%_G": pct("G"), "%_H": pct("H"),
        "karet_judikatury": len(have),
        "citaci_bez_karty": sum(len(r["bez_karty"]) for r in rows),
    }


if __name__ == "__main__":
    repo = Path(sys.argv[1]).resolve()
    rows, have = audit(repo)
    s = summary(repo.name, rows, have)
    print(json.dumps(s, ensure_ascii=False))
    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps({"souhrn": s, "oddily": rows}, ensure_ascii=False, indent=1))
    if "--baseline" in sys.argv:
        b = json.loads(Path(sys.argv[sys.argv.index("--baseline") + 1]).read_text())["souhrn"]
        horsi = [k for k in s if k.startswith("%_") and s[k] < b.get(k, 0)]
        if s["citaci_bez_karty"] > b.get("citaci_bez_karty", 0):
            horsi.append("citaci_bez_karty")
        if horsi:
            print("REGRESE proti baseline: " + ", ".join(horsi), file=sys.stderr)
            sys.exit(1)
        print("Bez regrese proti baseline.")
    if "--csv" in sys.argv:
        with open(sys.argv[sys.argv.index("--csv") + 1], "w", newline="") as fh:
            wr = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            wr.writeheader()
            for r in rows:
                wr.writerow({**r, "bez_karty": "; ".join(r["bez_karty"])})
