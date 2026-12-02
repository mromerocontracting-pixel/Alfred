S=6.0; OX=80; OY=296   # px per ft, origin of A's NW corner
def p(x,y): return f"{OX+x*S:.1f},{OY+y*S:.1f}"
def poly(pts,**a):
    attrs=" ".join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())
    return f'<polygon points="{" ".join(p(*q) for q in pts)}" {attrs}/>'
def line(a,b,**k):
    attrs=" ".join(f'{kk.replace("_","-")}="{v}"' for kk,v in k.items())
    return f'<line x1="{OX+a[0]*S:.1f}" y1="{OY+a[1]*S:.1f}" x2="{OX+b[0]*S:.1f}" y2="{OY+b[1]*S:.1f}" {attrs}/>'
def arrow(a,b,c="#1f2937"): return line(a,b,stroke=c,stroke_width=2.2,marker_end=f"url(#ah{'g' if c!='#1f2937' else ''})")
def text(x,y,t,size=11,anchor="middle",weight=400,fill="#111827",italic=False):
    st=' font-style="italic"' if italic else ''
    return f'<text x="{OX+x*S:.1f}" y="{OY+y*S:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}"{st}>{t}</text>'
G="#15803d"; GF="url(#hatch)"; TF="#dbeafe"
A=[(0,0),(32,0),(32,13),(30,13),(30,45),(32,45),(32,58),(0,58)]
B=[(12,58),(32,58),(32,53),(37,53),(37,91),(31.5,91),(31.5,109),(1,109),(1,87),(-4,87),(-4,69.5),(2.5,69.5),(2.5,63),(12,63)]
S1=(30,17);S2=(30,41);S3=(26,58)
o=[]
# Section B taper
o.append(poly(B,fill=TF,stroke="#1f2937",stroke_width=2))
o.append(line((17.5,58),(17.5,92),stroke="#1d4ed8",stroke_width=1.6,stroke_dasharray="6 4"))
o.append(line((17.5,92),(1,109),stroke="#1d4ed8",stroke_width=1.6,stroke_dasharray="6 4"))
o.append(line((17.5,92),(31.5,109),stroke="#1d4ed8",stroke_width=1.6,stroke_dasharray="6 4"))
for y in (66,88): o+= [arrow((15.5,y),(8.5,y)),arrow((19.5,y),(26.5,y))]
o.append(f'<rect x="{OX+3.5*S:.1f}" y="{OY+71*S:.1f}" width="{28*S:.1f}" height="{9.2*S:.1f}" rx="4" fill="#fff" fill-opacity="0.92" stroke="#93c5fd"/>')
o.append(arrow((17.5,96),(17.5,105.5)))
# Section A
o.append(poly(A,fill="#f9fafb",stroke="none"))
for c in ([(17.5,0),(32,0),(32,13),(30,13),S1],[S1,(25.5,29),S2],[S2,(30,45),(32,45),(32,58),S3]):
    o.append(poly(c,fill=GF,stroke=G,stroke_width=1.5))
o.append(line((25.5,29),(30,29),stroke=G,stroke_width=1.6,stroke_dasharray="3 3"))
o.append(line((28.4,45),(32,45),stroke=G,stroke_width=1.6,stroke_dasharray="3 3"))
o.append(poly(A,fill="none",stroke="#111827",stroke_width=5))
for y in (8,22,36,50): o.append(arrow((4,y),(14 if y in(8,) else 19,y)))
o += [arrow((27.5,4),(28.8,12.5),G),arrow((27.6,26),(29.1,20),G),arrow((27.6,32),(29.1,38),G),
      arrow((30.9,44),(30.4,42),G),arrow((29.6,48),(27.6,55.5),G),arrow((31,49),(29.5,56),G)]
for (x,y),lab,dx,dy in ((S1,"S-1",3.6,0.4),(S2,"S-2",3.6,0.4),(S3,"S-3",0,3.4)):
    h=1.1
    o.append(f'<rect x="{OX+(x-h)*S:.1f}" y="{OY+(y-h)*S:.1f}" width="{2*h*S:.1f}" height="{2*h*S:.1f}" fill="#fff" stroke="#b91c1c" stroke-width="2"/>')
    o.append(line((x-h,y-h),(x+h,y+h),stroke="#b91c1c",stroke_width=1.6)); o.append(line((x-h,y+h),(x+h,y-h),stroke="#b91c1c",stroke_width=1.6))
    o.append(text(x+dx,y+dy,lab,10,"middle",700,"#b91c1c"))
# labels
o += [text(13,25.5,"SECTION A",15,weight=700),text(13,28.4,"Front block · 1,805 SF",10.5),
      text(13,31.0,"Deck slopes to scuppers",10,italic=True,fill="#374151"),
      text(17.5,74.2,"SECTION B",15,weight=700),text(17.5,76.9,"Rear section · 1,785 SF",10.5),
      text(17.5,79.3,"New ¼\" per ft tapered insulation",10,italic=True,fill="#1d4ed8")]
# dims
o += [line((0,-3),(32,-3),stroke="#6b7280",stroke_width=1,marker_start="url(#d)",marker_end="url(#d)"),text(16,-3.8,"32'",11),
      line((-3,0),(-3,58),stroke="#6b7280",stroke_width=1,marker_start="url(#d)",marker_end="url(#d)"),
      f'<text x="{OX-3*S-6:.1f}" y="{OY+29*S:.1f}" font-size="11" text-anchor="middle" transform="rotate(-90 {OX-3*S-6:.1f} {OY+29*S:.1f})">58\'</text>',
      text(35.4,7,"13'",10,"start"),text(32.6,29.6,"32'",10,"start"),text(33.2,15,"2' jog",9,"start",fill="#6b7280")]
o += [text(16,-8.5,"MICHIGAN AVENUE (FRONT)",11,weight=700,fill="#374151"),text(17.5,113.5,"REAR ALLEY",11,weight=700,fill="#374151")]
drawing="\n".join(o)
legend_y=170
html=f'''<!doctype html><html><head><meta charset="utf-8"><title>Roof Drainage Plan</title>
<style>@page{{size:letter;margin:0}}body{{margin:0;font-family:Inter,"DejaVu Sans",sans-serif;color:#111827;background:#fff}}
.page{{width:816px;height:1056px;position:relative;box-sizing:border-box;padding:28px 36px}}
.hd{{border-bottom:3px solid #111827;padding-bottom:8px}}.co{{font-weight:800;font-size:17px;letter-spacing:.04em}}
.sub{{font-size:10.5px;color:#4b5563}}.t{{font-size:20px;font-weight:700;margin-top:10px}}.addr{{font-size:12.5px;color:#374151}}
.side{{position:absolute;left:420px;top:150px;width:360px;font-size:11.5px;line-height:1.45}}
.side h3{{font-size:12.5px;margin:14px 0 6px;text-transform:uppercase;letter-spacing:.05em}}
.lg{{display:flex;align-items:center;gap:10px;margin:5px 0}}.sw{{width:34px;height:18px;flex:none}}
ol{{padding-left:18px;margin:0}}li{{margin-bottom:6px}}
.ft{{position:absolute;bottom:26px;left:36px;right:36px;border-top:1px solid #d1d5db;padding-top:6px;font-size:9.5px;color:#6b7280;display:flex;justify-content:space-between}}
svg.plan{{position:absolute;left:0;top:0}}</style></head><body><div class="page">
<div class="hd"><div class="co">M. ROMERO'S ROOFING &amp; INSPECTIONS INC.</div>
<div class="sub">Family Owned &amp; Operated Since 1976 · Licensed General &amp; Roofing Contractor (CCC044016) · Miami-Dade &amp; Broward HVHZ</div>
<div class="t">Proposed Roof Drainage Plan</div><div class="addr">625 Michigan Ave, Miami Beach, FL · Exhibit 1 · December 2, 2026</div></div>
<svg class="plan" width="816" height="1056" xmlns="http://www.w3.org/2000/svg" font-family="Inter, DejaVu Sans, sans-serif">
<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="#1f2937"/></marker>
<marker id="ahg" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="{G}"/></marker>
<marker id="d" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M5,0V10" stroke="#6b7280" stroke-width="2"/></marker>
<pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="#dcfce7"/><line x1="0" y1="0" x2="0" y2="7" stroke="#22c55e" stroke-width="1.4"/></pattern></defs>
<g>{drawing}</g></svg>
<div class="side">
<h3>Legend</h3>
<div class="lg"><svg class="sw"><rect x="1" y="7" width="32" height="5" fill="#111827"/></svg>Parapet wall (Section A · 184 LF · 3' high)</div>
<div class="lg"><svg class="sw"><rect x="1" y="1" width="32" height="16" fill="url(#hatch)" stroke="{G}"/></svg>New tapered cricket, ½" per ft</div>
<div class="lg"><svg class="sw"><rect x="1" y="1" width="32" height="16" fill="{TF}" stroke="#1f2937"/></svg>New tapered insulation, ¼" per ft</div>
<div class="lg"><svg class="sw"><line x1="1" y1="9" x2="33" y2="9" stroke="#1d4ed8" stroke-width="2" stroke-dasharray="6 4"/></svg>High line of the taper (ridge)</div>
<div class="lg"><svg class="sw" viewBox="0 0 34 18"><line x1="2" y1="9" x2="28" y2="9" stroke="#1f2937" stroke-width="2.2"/><path d="M26,4L33,9L26,14z" fill="#1f2937"/></svg>Direction of water flow</div>
<div class="lg"><svg class="sw" viewBox="0 0 34 18"><rect x="10" y="2" width="14" height="14" fill="#fff" stroke="#b91c1c" stroke-width="2"/><path d="M10,2L24,16M10,16L24,2" stroke="#b91c1c" stroke-width="1.6"/></svg>Scupper (S-1, S-2, S-3)</div>
<h3>How water will drain</h3>
<ol>
<li><b>Section A (front, Michigan Ave):</b> the roof deck already slopes toward the scuppers. Today, water collects along that wall and ponds between and beside the scuppers. New tapered crickets at ½" per foot will split the flow and carry it into each scupper, so no water stays on the roof.</li>
<li><b>Section B (rear):</b> this area is flat today and ponds. A new tapered insulation system at ¼" per foot builds a high line down the middle, so water runs off the open edges on all three sides.</li>
<li>Both sections then receive the new GAF 3-ply hot-mopped modified bitumen roof over the new slope, so the drainage is built into the new roof and keeps working for its full life.</li>
</ol>
<h3>Notes</h3>
<ol>
<li>Schematic, not to scale. Section A dimensions and both areas are field-measured; the Section B outline follows the field sketch.</li>
<li>The final taper and cricket layout will be produced by the insulation supplier and field-verified before installation.</li>
</ol></div>
<div class="ft"><span>M. Romero's Roofing &amp; Inspections Inc. · Marc Romero · (305) 755-2659</span><span>Total roof area 3,590 SF (35.90 SQ)</span></div>
</div></body></html>'''
open("/home/user/Alfred/proposals/exhibits/2026-12-02_625_Michigan_Ave_Drainage_Plan.html","w").write(html)
