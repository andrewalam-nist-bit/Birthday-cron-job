#!/usr/bin/env python3
"""Check pe-prep/detail/<sector>.html against pe-prep/fragments/<sector>.html.

Usage: python3 pe-prep/check_detail.py <sector-id> [...]
"""
import html, pathlib, re, sys

ROOT = pathlib.Path(__file__).parent
ROW = re.compile(r'<div class="r( [a-z])?"><span>(.*?)</span><i style="--w:(-?\d+(?:\.\d+)?)"></i><b>([+\-\u2212]?\d+(?:\.\d+)?)</b></div>')


def blocks(text):
    """Return {(data-for, kind): inner_html} for div.size, div.pl, div.pl.cf blocks."""
    out = {}
    for m in re.finditer(r'<div class="(size|pl|pl cf)" data-for="([^"]+)"([^>]*)>', text):
        start, depth, end = m.start(), 0, None
        for t in re.finditer(r"<div\b|</div>", text[start:]):
            depth += 1 if t.group(0).startswith("<div") else -1
            if depth == 0:
                end = start + t.end()
                break
        key = (m.group(2), m.group(1))
        if key in out:
            out[key + ("dup",)] = True
        out[key] = (m.group(3), text[start:end] if end else "")
    return out


def num(s):
    return float(s.replace("\u2212", "-").replace("+", ""))


def rows(block):
    return [(cls.strip() if cls else "", html.unescape(lab), float(w), num(v)) for cls, lab, w, v in ROW.findall(block)]


def old_t_values(article):
    m = re.search(r'<div class="pl">(?:(?!<ul).)*', article, re.S)
    return [v for c, _, _, v in rows(m.group(0)) if c == "t"] if m else []


def check(sid):
    frag = (ROOT / "fragments" / f"{sid}.html").read_text()
    p = ROOT / "detail" / f"{sid}.html"
    if not p.exists():
        return [f"missing {p}"], []
    det = p.read_text()
    b = blocks(det)
    errs, warns = [], []
    arts = re.findall(r'<article class="sub" id="([^"]+)">(.*?)</article>', frag, re.S)
    want = [sid] + [a for a, _ in arts]
    for k in b:
        if len(k) == 3:
            errs.append(f"duplicate block {k[:2]}")
        elif k[0] not in want:
            errs.append(f"unknown data-for {k[0]}")
    # size blocks
    for fid in want:
        if (fid, "size") not in b:
            errs.append(f"{fid}: no size block")
            continue
        attrs, s = b[(fid, "size")]
        ms = re.search(r'data-short="([^"]+)"', attrs)
        if not ms:
            errs.append(f"{fid}: size block has no data-short")
        elif len(html.unescape(ms.group(1))) > 18:
            errs.append(f"{fid}: data-short longer than 18 chars: {ms.group(1)}")
        if '<p class="fig">' not in s:
            errs.append(f"{fid}: size block has no fig line")
        src = re.search(r'<p class="src">(.*?)</p>', s, re.S)
        if not src:
            errs.append(f"{fid}: size block has no src line")
        elif "<a href=\"http" not in src.group(1) and not text(src.group(1)).startswith("Basis:"):
            errs.append(f"{fid}: src has no link and does not start with 'Basis:'")
    # statements
    for aid, art in arts:
        olds = old_t_values(art)
        for kind in ("pl", "pl cf"):
            if (aid, kind) not in b:
                errs.append(f"{aid}: no {'cash flow' if kind == 'pl cf' else 'income statement'} block")
                continue
            r = rows(b[(aid, kind)][1])
            raw = len(re.findall(r'<div class="r', b[(aid, kind)][1]))
            name = "CF" if kind == "pl cf" else "IS"
            if raw != len(r):
                errs.append(f"{aid} {name}: {raw - len(r)} row(s) not in the exact row format")
            for c, lab, w, v in r:
                if abs(w - abs(v)) > 0.01:
                    errs.append(f"{aid} {name}: --w {w} does not match {v} ({lab})")
                if c not in ("", "s", "c", "t", "g"):
                    errs.append(f"{aid} {name}: unknown row class {c}")
            if not r:
                continue
            if kind == "pl":
                if r[0][0] != "" or abs(r[0][3] - 100) > 0.01:
                    errs.append(f"{aid} IS: first row must be revenue = 100")
                run = 100.0
                for c, lab, w, v in r[1:]:
                    if c == "c":
                        run -= abs(v)
                    elif c == "t":
                        if abs(v - run) > 0.51:
                            errs.append(f"{aid} IS: '{lab}' = {v} but running total is {run:g}")
                        run = v
                    elif c == "g":
                        run += abs(v)  # an addition below a subtotal, e.g. investment income
                newt = [v for c, _, _, v in r if c == "t"]
                for v in olds:
                    if not any(abs(v - x) < 0.01 for x in newt):
                        errs.append(f"{aid} IS: original subtotal {v:g} is not kept as a 't' row")
                labs = " ".join(lab.lower() for _, lab, _, _ in r)
                for need, words in [("G&A", ["general", "g&a", "administrative", "overhead"]), ("net income", ["net income", "net profit", "net earnings"])]:
                    if not any(wd in labs for wd in words):
                        warns.append(f"{aid} IS: no {need} line")
                if not any(wd in labs for wd in ["sales and marketing", "selling", "marketing", "s&m", "advertising", "sales"]):
                    warns.append(f"{aid} IS: no sales/marketing line")
                if len(r) < 10:
                    warns.append(f"{aid} IS: only {len(r)} rows")
            else:
                if r[0][0] != "t":
                    errs.append(f"{aid} CF: first row must be a 't' row")
                run = r[0][3]
                for c, lab, w, v in r[1:]:
                    if c == "c":
                        run -= abs(v)
                    elif c == "g":
                        run += abs(v)
                    elif c == "t":
                        if abs(v - run) > 0.51:
                            errs.append(f"{aid} CF: '{lab}' = {v} but running total is {run:g}")
                        run = v
                if r[-1][0] != "t":
                    errs.append(f"{aid} CF: last row must be a 't' row")
                if len(r) < 6:
                    warns.append(f"{aid} CF: only {len(r)} rows")
    for t in ["div", "p", "a", "b", "span"]:
        o, c = len(re.findall(rf"<{t}[\s>]", det)), det.count(f"</{t}>")
        if o != c:
            errs.append(f"unbalanced <{t}>: {o} open, {c} close")
    if re.search(r"&(?!amp;|lt;|gt;|quot;|#\d+;|[a-z]+;)", det):
        errs.append("bare & found (escape as &amp;)")
    if "~" in re.sub(r"<[^>]+>", "", det):
        warns.append("'~' found in text")
    return errs, warns


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def main():
    ok = True
    for sid in sys.argv[1:]:
        errs, warns = check(sid)
        for e in errs:
            print(f"ERROR {sid}: {e}")
        for w in warns:
            print(f"warn  {sid}: {w}")
        ok = ok and not errs
    print("OK" if ok else "FIX ERRORS")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
