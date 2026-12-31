"""Writes the figures and the subdomains into docs/index.html.

The list comes from docs/cbk_controls.json and the results from docs/sample.json.
Run it after changing either of them. With --check it writes nothing and fails if the page is behind.
"""
import json
import re
import sys
from fractions import Fraction
from html import escape
from pathlib import Path

DOCS = Path(__file__).parent / "docs"
WORDS = {"y": "Compliant", "p": "Partly compliant", "n": "Not compliant", "na": "Not applicable"}


def mean(values):
    return sum(values, Fraction(0)) / len(values)


def whole(share):
    """A percentage. It reads 100 only when nothing is left."""
    return 100 if share == 1 else min(99, int(share * 100 + Fraction(1, 2)))


def tenth(value):
    return f"{int(value * 10 + Fraction(1, 2)) / 10:.1f}"


def assess(catalog, sample):
    """Counts as chapter 3, section 5.2 of the framework does.

    A control is in place or it is not, what does not apply is left out, and the bank is the average of its domains.
    """
    domains = []
    for base in catalog["baselines"]:
        results = sample["results"].get(base["id"], {})
        out = sample["not_applicable"].get(base["id"], [])
        known = {s["id"] for d in base["domains"] for s in d["subdomains"]}
        assert set(results) | set(out) <= known, "the sample names a subdomain that is not in the list"
        for domain in base["domains"]:
            rows = []
            for sub in domain["subdomains"]:
                total = sub["controls"]
                met, level = results.get(sub["id"], (total, 3))
                assert 0 <= met <= total and 1 <= level <= 5, sub
                assert met == total or level < 3, f"{sub['id']}: level 3 needs every control in place"
                state = "na" if sub["id"] in out else "y" if met == total else "p" if met else "n"
                rows.append({**sub, "met": met, "level": level, "state": state})
            live = [r for r in rows if r["state"] != "na"]
            domains.append({
                "base": base, "id": domain["id"], "name": domain["name"], "see": domain.get("see"), "rows": rows, "live": live,
                "share": Fraction(sum(r["met"] for r in live), sum(r["controls"] for r in live)) if live else None,
                "level": mean([Fraction(r["level"]) for r in live]) if live else None,
            })
    scored = [d for d in domains if d["live"]]
    rows = [r for d in domains for r in d["rows"]]
    return {
        "domains": domains, "rows": rows,
        "share": whole(mean([d["share"] for d in scored])), "level": tenth(mean([d["level"] for d in scored])),
        "count": {s: sum(r["state"] == s for r in rows) for s in WORDS},
    }


def figures(a):
    n = a["count"]
    return f"""
      <div><dt>Compliance</dt><dd>{a['share']}%</dd></div>
      <div><dt>Compliant</dt><dd class="y">{n['y']}</dd></div>
      <div><dt>Partly</dt><dd class="p">{n['p']}</dd></div>
      <div><dt>Not compliant</dt><dd class="n">{n['n']}</dd></div>
      <div><dt>Average maturity, out of 5</dt><dd>{a['level']}</dd></div>
    """


def anchor(domain, row):
    return f"s-{domain['base']['id']}-{row['id']}"


def cell(domain, r):
    said = f"{escape(r['name'])}, {WORDS[r['state']].lower()}"
    return f'<a class="{r["state"]}" href="#{anchor(domain, r)}" title="{r["id"]} {said}">{r["id"]}<span class="unseen"> {said}</span></a>'


def domain_row(d):
    name = escape(d["name"])
    if d["see"]:
        return f'<tr class="see"><th scope="row">{name}</th><td colspan="2">Assessed in the {escape(d["see"])}</td></tr>'
    cells = '<div class="cells">' + "".join(cell(d, r) for r in d["rows"]) + "</div>"
    if not d["live"]:
        return f'<tr><th scope="row">{name}<span>Not applicable</span></th><td>{cells}</td><td class="mat none"></td></tr>'
    met = sum(r["state"] == "y" for r in d["live"])
    level = tenth(d["level"])
    return (f'<tr><th scope="row">{name}<span>{whole(d["share"])}%, {met} of {len(d["live"])} compliant</span></th><td>{cells}</td>'
            f'<td class="mat"><b>{level}</b><span class="track" aria-hidden="true"><i style="width:{float(level) * 20:.0f}%"></i></span></td></tr>')


def board(a):
    out = []
    for base in dict.fromkeys(d["base"]["id"] for d in a["domains"]):
        mine = [d for d in a["domains"] if d["base"]["id"] == base]
        out.append(f'\n        <tbody>\n          <tr class="base"><th scope="rowgroup" colspan="3">{escape(mine[0]["base"]["name"])}</th></tr>')
        out += [f"\n          {domain_row(d)}" for d in mine]
        out.append("\n        </tbody>")
    return "".join(out) + "\n        "


def listing(a):
    out = []
    for d in a["domains"]:
        if not d["rows"]:
            continue
        base = d["base"]
        label = f'<span>{escape(base["name"])}</span>'
        out.append(f'\n      <tbody>\n        <tr class="dom"><th scope="rowgroup" colspan="4">{label}{d["id"]}. {escape(d["name"])}</th></tr>')
        for r in d["rows"]:
            count = "" if r["state"] == "na" else f'{r["met"]} of {r["controls"]} controls'
            out.append(f'\n        <tr id="{anchor(d, r)}" data-s="{r["state"]}"><td class="id">{r["id"]}</td><td>{escape(r["name"])}</td>'
                       f'<td class="ct">{count}</td><td class="st {r["state"]}">{WORDS[r["state"]]}</td></tr>')
        out.append("\n      </tbody>")
    return "".join(out) + "\n    "


def main():
    catalog = json.loads((DOCS / "cbk_controls.json").read_text("utf-8"))
    sample = json.loads((DOCS / "sample.json").read_text("utf-8"))
    result = assess(catalog, sample)
    page = DOCS / "index.html"
    old = new = page.read_text("utf-8")
    for name, text in {"figures": figures(result), "board": board(result), "list": listing(result)}.items():
        new, n = re.subn(rf"(<!-- {name} -->).*?(<!-- /{name} -->)", lambda m: m[1] + text + m[2], new, flags=re.S)
        assert n == 1, f"docs/index.html has no place for the {name}"
    print(f"{result['share']}% compliance, maturity {result['level']}, {result['count']}")
    if "--check" in sys.argv:
        sys.exit("docs/index.html is behind, run build.py" if new != old else 0)
    page.write_text(new, "utf-8")


if __name__ == "__main__":
    main()
