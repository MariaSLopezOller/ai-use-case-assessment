"""AI use-case assessment: reads use_cases.csv, places each case in a quadrant
and writes report/index.html (value versus risk chart and one card per case).

Usage: python assess.py [use_cases.csv]
"""
import csv
import html
import json
import sys
from collections import defaultdict
from pathlib import Path

QUADRANTS = {
    "Build now": "Value 4-5, risk 1-3. Build it with the listed controls.",
    "Govern first": "Value 4-5, risk 4-5. Put the controls in place before building.",
    "Quick win": "Value 1-3, risk 1-3, easy to build. Do it if it is cheap.",
    "Later": "Value 1-3, risk 1-3, hard to build. Park it.",
    "Do not build": "Low value and high risk, or a prohibited practice.",
}
ORDER = list(QUADRANTS)


def quadrant(row):
    v, f, r = int(row["value"]), int(row["feasibility"]), int(row["risk"])
    if row["ai_act_tier"].lower().startswith("prohibited") or (v <= 3 and r >= 4):
        return "Do not build"
    if v >= 4:
        return "Govern first" if r >= 4 else "Build now"
    return "Quick win" if f >= 4 else "Later"


def load(path):
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        for k in ("value", "feasibility", "risk"):
            n = int(row[k])
            if not 1 <= n <= 5:
                raise ValueError(f"case {row['id']}: {k} must be 1-5, got {n}")
        row["quadrant"] = quadrant(row)
    return rows


def chart(rows):
    W, H, L, R, T, B = 640, 440, 64, 24, 24, 56
    pw, ph = W - L - R, H - T - B
    x = lambda risk: L + (risk - 0.5) / 5 * pw
    y = lambda val: T + (5.5 - val) / 5 * ph
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="chart-title chart-desc" class="chart">',
           '<title id="chart-title">Value versus risk of each AI use case</title>',
           '<desc id="chart-desc">Each dot is a group of use cases with the same value and risk score. '
           'The full data is in the table below.</desc>']
    # quadrant split at 3.5 on both axes
    xm, ym = x(3.5), y(3.5)
    out.append(f'<rect x="{xm}" y="{T}" width="{L + pw - xm}" height="{ym - T}" class="zone-govern"/>')
    labels = [("Build now", L + 8, T + 18, "start"), ("Govern first", L + pw - 8, T + 18, "end"),
              ("Quick win / later", L + 8, T + ph - 10, "start"), ("Do not build", L + pw - 8, T + ph - 10, "end")]
    for text, lx, ly, anchor in labels:
        out.append(f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" class="zone-label">{text}</text>')
    out.append(f'<line x1="{xm}" y1="{T}" x2="{xm}" y2="{T + ph}" class="split"/>')
    out.append(f'<line x1="{L}" y1="{ym}" x2="{L + pw}" y2="{ym}" class="split"/>')
    for i in range(1, 6):
        out.append(f'<text x="{x(i)}" y="{T + ph + 20}" text-anchor="middle" class="tick">{i}</text>')
        out.append(f'<text x="{L - 12}" y="{y(i) + 4}" text-anchor="end" class="tick">{i}</text>')
    out.append(f'<line x1="{L}" y1="{T + ph}" x2="{L + pw}" y2="{T + ph}" class="axis"/>')
    out.append(f'<text x="{L + pw / 2}" y="{H - 8}" text-anchor="middle" class="axis-title">Risk (1 low to 5 high)</text>')
    out.append(f'<text transform="translate(16 {T + ph / 2}) rotate(-90)" text-anchor="middle" class="axis-title">Value (1 low to 5 high)</text>')
    groups = defaultdict(list)
    for row in rows:
        groups[(int(row["risk"]), int(row["value"]))].append(row)
    for (risk, val), members in sorted(groups.items()):
        cx, cy = x(risk), y(val)
        ids = " · ".join(m["id"] for m in members)
        tip = json.dumps([f'{m["id"]}. {m["use_case"]} (feasibility {m["feasibility"]})' for m in members])
        out.append(f'<g class="pt" tabindex="0" data-tip="{html.escape(tip)}">'
                   f'<circle cx="{cx}" cy="{cy}" r="20" class="hit"/>'
                   f'<circle cx="{cx}" cy="{cy}" r="7" class="dot"/>'
                   f'<text x="{cx + 12}" y="{cy - 10}" class="pt-label">{ids}</text></g>')
    out.append("</svg>")
    return "\n".join(out)


def page(rows):
    esc = html.escape
    counts = {q: sum(r["quadrant"] == q for r in rows) for q in ORDER}
    summary = " · ".join(f"{q}: {n}" for q, n in counts.items() if n)
    table = ["<table><thead><tr><th>#</th><th>Use case</th><th>Value</th><th>Feasibility</th>"
             "<th>Risk</th><th>AI Act</th><th>Decision</th></tr></thead><tbody>"]
    for r in sorted(rows, key=lambda r: (ORDER.index(r["quadrant"]), -int(r["value"]), int(r["risk"]))):
        table.append(f'<tr><td>{esc(r["id"])}</td><td>{esc(r["use_case"])}</td><td class="n">{r["value"]}</td>'
                     f'<td class="n">{r["feasibility"]}</td><td class="n">{r["risk"]}</td>'
                     f'<td>{esc(r["ai_act_tier"])}</td><td>{esc(r["quadrant"])}</td></tr>')
    table.append("</tbody></table>")
    cards = []
    for q in ORDER:
        members = [r for r in rows if r["quadrant"] == q]
        if not members:
            continue
        cards.append(f'<h3>{esc(q)}</h3><p class="muted">{esc(QUADRANTS[q])}</p>')
        for r in members:
            controls = "".join(f"<li>{esc(c.strip())}</li>" for c in r["controls_before_build"].split(";") if c.strip())
            cards.append(f'<article class="card"><h4>{esc(r["id"])}. {esc(r["use_case"])}</h4>'
                         f'<p><strong>AI Act:</strong> {esc(r["ai_act_tier"])}</p>'
                         f'<p><strong>Other rules:</strong> {esc(r["other_rules"])}</p>'
                         f'<p><strong>Why this value:</strong> {esc(r["why_value"])}. '
                         f'<strong>Why this risk:</strong> {esc(r["why_risk"])}.</p>'
                         f'<p><strong>Controls before building:</strong></p><ul>{controls}</ul></article>')
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI use-case assessment</title>
<style>
:root {{ --surface-1:#191919; --surface-2:#232323; --text-primary:#efefef; --text-secondary:#9c9c9c;
  --grid:#383838; --series-1:#338ced; color-scheme:dark; }}
body {{ margin:0; background:var(--surface-1); color:var(--text-primary);
  font:16px/1.55 system-ui, -apple-system, "Segoe UI", sans-serif; }}
main {{ max-width:900px; margin:0 auto; padding:32px 20px 64px; }}
h1 {{ font-size:28px; margin:0 0 8px; }} h2 {{ margin-top:40px; }} h3 {{ margin:32px 0 4px; }}
.muted {{ color:var(--text-secondary); }}
.chart {{ width:100%; height:auto; background:var(--surface-1); }}
.zone-govern {{ fill:var(--surface-2); }}
.zone-label {{ fill:var(--text-secondary); font-size:12px; }}
.split {{ stroke:var(--grid); stroke-dasharray:4 4; }}
.axis {{ stroke:var(--grid); }}
.tick, .axis-title {{ fill:var(--text-secondary); font-size:12px; }}
.dot {{ fill:var(--series-1); stroke:var(--surface-1); stroke-width:2; }}
.hit {{ fill:transparent; }}
.pt {{ cursor:pointer; outline:none; }}
.pt:hover .dot, .pt:focus .dot {{ r:9; }}
.pt-label {{ fill:var(--text-primary); font-size:12px; }}
#tip {{ position:fixed; pointer-events:none; background:#2c2c2c; color:var(--text-primary); border:1px solid var(--grid);
  border-radius:6px; padding:8px 10px; font-size:13px; max-width:320px; display:none; }}
table {{ width:100%; border-collapse:collapse; font-size:14px; }}
th, td {{ text-align:left; padding:6px 8px; border-bottom:1px solid var(--grid); vertical-align:top; }}
th {{ color:var(--text-secondary); font-weight:600; }} td.n {{ text-align:right; font-variant-numeric:tabular-nums; }}
.card {{ background:var(--surface-2); border-radius:8px; padding:4px 16px 8px; margin:12px 0; }}
.card h4 {{ margin:12px 0 8px; }} .card p {{ margin:6px 0; }}
a {{ color:#7db5f2; }}
</style></head><body><main>
<h1>AI use-case assessment</h1>
<p>Which AI should a company build, and with which controls? Thirteen analytics and marketing use cases scored on value,
feasibility and risk, with the EU AI Act tier and the controls each one needs before work starts.</p>
<p class="muted">{esc(summary)}. Portfolio exercise, not legal advice.</p>
<h2>Value versus risk</h2>
<p class="muted">Dots show the case numbers. Hover or focus a dot to see the cases.</p>
{chart(rows)}
<div id="tip" role="tooltip"></div>
<h2>All cases</h2>
{"".join(table)}
<h2>Decisions and controls</h2>
{"".join(cards)}
<p class="muted">Method: value and feasibility follow the prioritisation frameworks from MIT xPRO's
"Designing and Building AI Products and Services"; risk adds the AI Act tier, GDPR and consumer law.
See docs/method.md and docs/ai-act-map.md.</p>
</main>
<script>
const tip = document.getElementById('tip');
document.querySelectorAll('.pt').forEach(g => {{
  const show = e => {{
    tip.innerHTML = JSON.parse(g.dataset.tip).map(t => t.replace(/[&<>]/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;'}})[c])).join('<br>');
    tip.style.display = 'block';
    const b = g.getBoundingClientRect();
    const px = e && e.clientX ? e.clientX : b.right, py = e && e.clientY ? e.clientY : b.top;
    tip.style.left = Math.min(px + 14, window.innerWidth - 340) + 'px';
    tip.style.top = (py + 14) + 'px';
  }};
  g.addEventListener('mousemove', show); g.addEventListener('focus', () => show());
  g.addEventListener('mouseleave', () => tip.style.display = 'none');
  g.addEventListener('blur', () => tip.style.display = 'none');
}});
</script>
</body></html>
"""


def main():
    src = Path(sys.argv[1] if len(sys.argv) > 1 else "use_cases.csv")
    rows = load(src)
    out = Path("report/index.html")
    out.parent.mkdir(exist_ok=True)
    out.write_text(page(rows), encoding="utf-8")
    for q in ORDER:
        ids = [r["id"] for r in rows if r["quadrant"] == q]
        if ids:
            print(f"{q:13} {', '.join(ids)}")
    print(f"Report: {out}")


if __name__ == "__main__":
    main()
