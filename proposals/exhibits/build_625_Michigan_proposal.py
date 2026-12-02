"""Build the client PDF for 625 Michigan Ave from the proposal markdown + exhibits.

Run from the repo root:  python3 proposals/exhibits/build_625_Michigan_proposal.py
Writes proposals/exhibits/2026-12-02_625_Michigan_Ave_Proposal_DRAFT.html and .pdf.
Blanks written as [ ... ] are highlighted yellow so nothing unfilled goes out.
"""
import base64, html, re, subprocess, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
MD = ROOT / "proposals/2026-12-02_625_Michigan_Ave_Proposal_DRAFT.md"
EX = ROOT / "proposals/exhibits"
OUT = EX / "2026-12-02_625_Michigan_Ave_Proposal_DRAFT"
PLAN_PNG = EX / "2026-12-02_625_Michigan_Ave_Drainage_Plan.png"
PHOTOS = [
    ("IMG_5692", "Front of the building on Michigan Ave (Section A)."),
    ("IMG_5690", "Rear of the building from the alley: open eave of Section B and overhead power lines."),
    ("IMG_5680", "Section A: tarps and buckets in place over active leaks; dark stains where water ponds along the parapet."),
    ("IMG_5681", "Section A: temporary tarp and buckets next to the parapet and scupper."),
    ("IMG_5673", "Section A: ponding stains along the parapet wall at the scupper openings."),
    ("IMG_5672", "Section A: parapet wall run; bare, cracked concrete parapet tops."),
    ("IMG_5667", "Core sample: white coating over several layers of old asphalt roofing."),
    ("IMG_5669", "Core cut through the existing roof down to the wood deck."),
    ("IMG_5665", "Exterior scupper outlet: rusted conductor head and strap."),
    ("IMG_5687", "Section B: ponding stains and temporary tarps over leaks."),
    ("IMG_5688", "Section B: roof curb, vent pipes, and pipes through the back wall of Section A."),
    ("IMG_5684", "Section B: open roof edge; fascia split at the corner."),
]


def b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", t)
    t = re.sub(r"(\$?\[[^\]]*\](?:/\w+)?)", r'<mark>\1</mark>', t)
    return t


def md_to_html(md):
    body = md.split("\n---\n", 1)[1]  # drop the internal status lines above the first rule
    out, lines, i = [], body.strip().splitlines(), 0
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1
        elif l.startswith("## "):
            out.append(f"<h2>{inline(l[3:])}</h2>"); i += 1
        elif l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip("|").split("|")]); i += 1
            h, rs = rows[0], rows[2:]
            t = "<table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in h) + "</tr>"
            for r in rs:
                cls = ' class="tot"' if r[0].startswith("**TOTAL") else ""
                t += f"<tr{cls}>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
            out.append(t + "</table>")
        elif re.match(r"^(- |\d+\. )", l):
            tag = "ol" if l[0].isdigit() else "ul"
            items = []
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i]):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i])); i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(## |\||- |\d+\. )", lines[i]):
                para.append(inline(lines[i])); i += 1
            out.append("<p>" + "<br>".join(para) + "</p>")
    return "\n".join(out)


CSS = """
@page{size:letter;margin:0.55in 0.6in 0.7in}
body{font-family:Inter,"DejaVu Sans",sans-serif;font-size:10.5px;line-height:1.5;color:#111827;margin:0}
.hd{border-bottom:3px solid #111827;padding-bottom:8px;margin-bottom:12px}
.co{font-weight:800;font-size:17px;letter-spacing:.04em}.sub{font-size:9.5px;color:#4b5563}
h2{font-size:12.5px;text-transform:uppercase;letter-spacing:.05em;margin:16px 0 6px;border-bottom:1px solid #d1d5db;padding-bottom:3px;break-after:avoid}
p{margin:6px 0}ul,ol{margin:4px 0 8px;padding-left:20px}li{margin-bottom:3px}
table{width:100%;border-collapse:collapse;margin:6px 0 10px;break-inside:avoid}
th{background:#111827;color:#fff;text-align:left;padding:5px 6px;font-size:9.5px}
td{border-bottom:1px solid #e5e7eb;padding:5px 6px;vertical-align:top}
td:nth-child(n+2),th:nth-child(n+2){white-space:nowrap;text-align:right}
tr.tot td{font-weight:700;border-top:2px solid #111827;background:#f3f4f6}
mark{background:#fde68a;padding:0 2px}code{font-size:9px}
.ex{break-before:page}.ex h2{margin-top:0}
.plan{display:block;height:8.9in;width:auto;margin:0 auto;border:1px solid #e5e7eb}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
figure{margin:0;break-inside:avoid}figure img{width:100%;height:200px;object-fit:cover;background:#f3f4f6;border:1px solid #e5e7eb}
figcaption{font-size:9.5px;color:#374151;margin-top:3px}figcaption b{color:#111827}
"""


def build():
    body = md_to_html(MD.read_text())
    figs = "".join(
        f'<figure><img src="{b64(EX / "625_Michigan_photos" / (n + ".jpg"), "image/jpeg")}">'
        f"<figcaption><b>{k + 1}.</b> {html.escape(c)}</figcaption></figure>"
        for k, (n, c) in enumerate(PHOTOS))
    pages = [figs]
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><title>Roofing Proposal</title><style>{CSS}</style></head><body>
<div class="hd"><div class="co">M. ROMERO'S ROOFING &amp; INSPECTIONS INC.</div>
<div class="sub">Family Owned &amp; Operated Since 1976 · Licensed General &amp; Roofing Contractor (CCC044016) · Miami-Dade &amp; Broward HVHZ</div></div>
{body}
<div class="ex"><h2>Exhibit 1 — Proposed Roof Drainage Plan</h2><img class="plan" src="{b64(PLAN_PNG, 'image/png')}"></div>
<div class="ex"><h2>Exhibit 2 — Site Photos, December 2, 2026</h2><div class="grid">{figs}</div></div>
</body></html>"""
    OUT.with_suffix(".html").write_text(doc)
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{OUT}.html');await p.pdf({{path:'{OUT}.pdf',format:'Letter',printBackground:true,displayHeaderFooter:true,
headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:8px;color:#6b7280;width:100%;padding:0 0.6in;display:flex;justify-content:space-between"><span>625 Michigan Ave, Miami Beach · Proposal · December 2, 2026</span><span>Page <span class=pageNumber></span> of <span class=totalPages></span></span></div>'}});await b.close()}})();"""
    subprocess.run(["node", "-e", js], check=True)
    print("wrote", OUT.with_suffix(".pdf"))


if __name__ == "__main__":
    build()
