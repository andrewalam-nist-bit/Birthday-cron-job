#!/usr/bin/env python3
"""Assemble the US industry primer from sector fragments."""
import html, re, sys, pathlib

ROOT = pathlib.Path(__file__).parent
ORDER = ["tech", "hc", "cons", "ind", "svcs", "fin", "re", "energy", "util", "mat", "tmt"]
LABELS = ["Gross margin", "EBITDA margin", "Capex / revenue", "Cash conversion",
          "Working capital", "Cyclicality", "Typical valuation", "LBO leverage"]
AXIS_MAX = 30.0


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def esc(s):
    return html.escape(s, quote=True)


def parse(frag, sid):
    m = re.search(r'<section class="sector" id="([^"]+)" data-name="([^"]+)" data-line="([^"]+)"', frag)
    if not m or m.group(1) != sid:
        sys.exit(f"bad section tag in {sid}")
    name, line = html.unescape(m.group(2)), m.group(3)
    subs = []
    for am in re.finditer(r'<article class="sub" id="([^"]+)">(.*?)</article>', frag, re.S):
        aid, body = am.group(1), am.group(2)
        h = re.search(r"<h3>(.*?)</h3>", body, re.S)
        dl = re.search(r'<dl class="stats">(.*?)</dl>', body, re.S)
        if not h or not dl:
            sys.exit(f"missing h3/stats in {aid}")
        dts = [text(x) for x in re.findall(r"<dt>(.*?)</dt>", dl.group(1), re.S)]
        dds = [text(x) for x in re.findall(r"<dd>(.*?)</dd>", dl.group(1), re.S)]
        if dts[:8] != LABELS:
            print(f"warn: {aid} labels {dts}", file=sys.stderr)
        subs.append({"id": aid, "name": text(h.group(1)), "stats": dict(zip(dts, dds))})
    return {"id": sid, "name": name, "line": line, "subs": subs, "html": frag}


def ebitda_mid(val):
    v = val.replace("–", "-").replace("—", "-")
    if not re.search(r"EBITDA(?![RX])", v):
        return None
    m = re.search(r"(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*x", v)
    if m:
        return (float(m.group(1)) + float(m.group(2))) / 2
    m = re.search(r"(\d+(?:\.\d+)?)\s*x", v)
    return float(m.group(1)) if m else None


def fmtx(x):
    return f"{x:.0f}x" if abs(x - round(x)) < 0.05 else f"{x:.1f}x"


def hero(sectors):
    n_sub = sum(len(s["subs"]) for s in sectors)
    rows = []
    for s in sectors:
        pts = []
        for sub in s["subs"]:
            mid = ebitda_mid(sub["stats"].get("Typical valuation", ""))
            if mid is not None:
                pts.append((mid, sub))
        pts.sort(key=lambda p: p[0])
        other = len(s["subs"]) - len(pts)
        dots, seg, labs = [], "", ""
        if pts:
            lo, hi = pts[0][0], pts[-1][0]
            pos = lambda x: min(x, AXIS_MAX) / AXIS_MAX * 100
            seg = f'<span class="seg" style="left:{pos(lo):.1f}%;width:{max(pos(hi)-pos(lo),0.0):.1f}%"></span>'
            for mid, sub in pts:
                t = f'{sub["name"]}: {sub["stats"]["Typical valuation"]}'
                dots.append(f'<a class="dot" href="#{sub["id"]}" style="left:{pos(mid):.1f}%" title="{esc(t)}"><span class="sr">{esc(t)}</span></a>')
            short = lambda nm: re.split(r" & |, |: | \(", nm)[0]
            lo_n, hi_n = short(pts[0][1]["name"]), short(pts[-1][1]["name"])
            lo_t, hi_t = f"{lo_n} {fmtx(lo)}", f"{hi_n} {fmtx(hi)}"
            if len(pts) > 1 and pos(hi) - pos(lo) > (len(lo_t) + len(hi_t)) * 1.05 + 3:
                labs = (f'<span class="lab" style="left:{pos(lo):.1f}%">{esc(lo_t)}</span>'
                        f'<span class="lab r" style="left:{pos(hi):.1f}%">{esc(hi_t)}</span>')
            rng = fmtx(lo) if len(pts) == 1 else f"{fmtx(lo)[:-1]}–{fmtx(hi)}"
        else:
            rng = ""
        note = f' title="{other} valued on other metrics"' if other else ""
        rows.append(
            f'<div class="mrow" data-line="{s["line"]}"><a href="#{s["id"]}"{note}>{esc(s["name"])}<small>{rng}</small></a>'
            f'<div class="trk">{seg}{"".join(dots)}{labs}</div></div>')
    ticks = "".join(f'<span style="left:{t/AXIS_MAX*100:.1f}%">{t}x</span>' for t in range(0, 31, 5))
    nav = "".join(f'<a href="#{s["id"]}" data-line="{s["line"]}"><i></i>{esc(s["name"])}</a>' for s in sectors)
    nav = '<a href="#how-to-read" data-line="black"><i></i>How to read</a><a href="#compare" data-line="black"><i></i>Compare all</a>' + nav
    return f'''<header class="band hero">
  <div class="wrap">
    <div class="top">
      <div>
        <h1>US industry primer</h1>
        <p class="lede">This covers every sector a mega-cap private equity interviewer is likely to raise, broken down to the sub-industry. For each one you will learn how it makes money, what its P&amp;L, cash flow and balance sheet look like, which metrics and multiples matter, the tailwinds and headwinds it faces, who wins and why, and what a buyout investor looks for.</p>
      </div>
      <div class="nums">
        <div><b>{len(sectors)}</b><span>sectors</span></div>
        <div><b>{n_sub}</b><span>sub-industries</span></div>
        <div><b>{n_sub*8}</b><span>benchmarks</span></div>
      </div>
    </div>
    <div class="map" aria-label="Typical EV to EBITDA by sub-industry">
      <h2>Where every industry trades</h2>
      <p class="sub-t">Each station marks a sub-industry at the midpoint of its typical EV / EBITDA range, and each line runs from a sector's cheapest industry to its most expensive. Select a station to jump to that industry.</p>
      {"".join(rows)}
      <div class="axis"><span></span><div class="ticks">{ticks}</div></div>
      <p class="foot">These are approximate ranges across a full cycle for US public companies and buyouts, and any midpoint above 30x is drawn at 30x. Some sub-industries have no station because the market values them on something other than EBITDA. Banks and insurers trade on earnings and book value, real estate on cap rates, and oil producers on their reserves.</p>
    </div>
  </div>
</header>
<nav class="nav" aria-label="Sectors"><div class="wrap">{nav}</div></nav>
'''


def compare(sectors):
    rows = []
    for s in sectors:
        for sub in s["subs"]:
            st = sub["stats"]
            cells = "".join(f"<td>{esc(st.get(l, ''))}</td>" for l in LABELS)
            rows.append(f'<tr data-line="{s["line"]}"><td><i></i>{esc(s["name"])}</td><td><a href="#{sub["id"]}">{esc(sub["name"])}</a></td>{cells}</tr>')
    heads = "".join(f'<th><button type="button" data-k="{i+2}">{esc(l)}</button></th>' for i, l in enumerate(LABELS))
    return f'''<section class="band cmp" id="compare">
  <div class="wrap">
    <h2>Compare every sub-industry</h2>
    <p class="lede">Here are all the benchmarks in one table. Select a column heading to sort it, or type in the box to filter by sector, industry or any value.</p>
    <div class="tools"><input id="cmp-q" type="search" placeholder="Filter, e.g. software, negative, Very high" aria-label="Filter industries"><span class="count" id="cmp-n"></span></div>
    <div class="scroll"><table class="all" id="cmp-t">
      <thead><tr><th><button type="button" data-k="0">Sector</button></th><th><button type="button" data-k="1">Sub-industry</button></th>{heads}</tr></thead>
      <tbody>{"".join(rows)}</tbody>
    </table></div>
    <p class="hint">Number columns sort by the first number in each cell. The valuation column mixes metrics, such as EBITDA multiples, P/E, book value and cap rates, so always read the number together with the metric it names.</p>
  </div>
</section>
'''


SCRIPT = r'''<script>
{
  const t = document.getElementById('cmp-t');
  const q = document.getElementById('cmp-q');
  const n = document.getElementById('cmp-n');
  const body = t.tBodies[0];
  const rows = Array.from(body.rows);
  const cyc = {'low':1,'moderate':2,'high':3,'very high':4};
  const key = (r, k) => {
    const s = r.cells[k].textContent.trim();
    const low = s.toLowerCase();
    for (const c of ['very high','high','moderate','low']) if (low.startsWith(c)) return cyc[c];
    const m = s.replace(/[\u2013\u2014]/g,'-').match(/-?\d+(\.\d+)?/);
    if (m) return parseFloat(m[0]);
    return s;
  };
  const count = () => { const v = rows.filter(r => !r.hidden).length; n.textContent = v + ' of ' + rows.length + ' shown'; };
  let last = -1, dir = 1;
  t.tHead.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const k = +b.dataset.k;
    dir = (k === last) ? -dir : 1; last = k;
    const sorted = rows.slice().sort((a, b2) => {
      const x = key(a, k), y = key(b2, k);
      if (typeof x === 'number' && typeof y === 'number') return (x - y) * dir;
      if (typeof x === 'number') return -1;
      if (typeof y === 'number') return 1;
      return String(x).localeCompare(String(y)) * dir;
    });
    sorted.forEach(r => body.appendChild(r));
  });
  q.addEventListener('input', () => {
    const v = q.value.trim().toLowerCase();
    rows.forEach(r => { r.hidden = v !== '' && !r.textContent.toLowerCase().includes(v); });
    count();
  });
  count();
  addEventListener('claude:export', e => {
    const heads = Array.from(t.tHead.rows[0].cells).map(c => c.textContent.trim());
    e.detail.setRows('#cmp-t', rows.map(r => Object.fromEntries(heads.map((h, i) => [h, r.cells[i].textContent.trim()]))));
  });
}
</script>'''


def merge_winds(frag, sid):
    """Insert tailwind/headwind blocks from winds/<sid>.html into the sector fragment."""
    p = ROOT / "winds" / f"{sid}.html"
    if not p.exists():
        print(f"no winds for {sid}", file=sys.stderr)
        return frag
    w = p.read_text()
    blocks = {}
    for m in re.finditer(r'<div class="winds" data-for="([^"]+)">', w):
        start, depth, i = m.start(), 0, m.start()
        for t in re.finditer(r"<div\b|</div>", w[start:]):
            depth += 1 if t.group(0).startswith("<div") else -1
            if depth == 0:
                i = start + t.end()
                break
        blocks[m.group(1)] = w[start:i].replace(f' data-for="{m.group(1)}"', "")
    if sid in blocks:
        b = blocks.pop(sid).replace('class="winds"', 'class="winds sw"', 1)
        frag = frag.replace('<h3>Sub-industries at a glance</h3>', b + '\n    <h3>Sub-industries at a glance</h3>', 1)
    else:
        print(f"winds: no sector block for {sid}", file=sys.stderr)
    out, missing = [], []
    for part in re.split(r'(<article class="sub" id="[^"]+">.*?</article>)', frag, flags=re.S):
        m = re.match(r'<article class="sub" id="([^"]+)">', part)
        if m:
            aid = m.group(1)
            b = blocks.pop(aid, None)
            if b is None:
                missing.append(aid)
            else:
                anchor = "<h4>Players and competitive dynamics</h4>"
                if anchor in part:
                    part = part.replace(anchor, b + "\n    " + anchor, 1)
                else:
                    part = part.replace('<div class="pe">', b + '\n    <div class="pe">', 1)
        out.append(part)
    if missing:
        print(f"winds: missing blocks for {missing}", file=sys.stderr)
    if blocks:
        print(f"winds: unused blocks {list(blocks)}", file=sys.stderr)
    return "".join(out)


def main():
    sectors = []
    for sid in ORDER:
        p = ROOT / "fragments" / f"{sid}.html"
        if not p.exists():
            print(f"missing {sid}", file=sys.stderr)
            continue
        sectors.append(parse(merge_winds(p.read_text(), sid), sid))
    head = (ROOT / "shell_head.html").read_text()
    intro = (ROOT / "shell_intro.html").read_text()
    body = "\n".join(s["html"] for s in sectors)
    foot = ('<footer class="band"><div class="wrap"><p>The figures here are typical, approximate ranges for US public companies and buyouts. '
            'They are meant for interview preparation, not investment decisions. Company ownership and deal status reflect what was known '
            'through mid-2026 and change often, so check anything you plan to cite.</p></div></footer>')
    out = head + hero(sectors) + intro + compare(sectors) + body + foot + SCRIPT + "\n</body>\n</html>\n"
    (ROOT / "primer.html").write_text(out)
    for s in sectors:
        print(s["id"], len(s["subs"]), [x["id"] for x in s["subs"] if ebitda_mid(x["stats"].get("Typical valuation", "")) is None])
    print("bytes", len(out))


if __name__ == "__main__":
    main()
