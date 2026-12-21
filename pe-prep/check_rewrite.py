#!/usr/bin/env python3
"""Check a rewritten primer fragment against its frozen original.

Usage: python3 pe-prep/check_rewrite.py <sector-id> [<sector-id> ...]
"""
import html, pathlib, re, sys
from collections import Counter

ROOT = pathlib.Path(__file__).parent
TAGS = ["section", "article", "div", "ul", "ol", "li", "p", "table", "tr", "td", "th", "dl", "dt", "dd", "h2", "h3", "h4", "b", "a"]
NUM = re.compile(r"\d+(?:[.,]\d+)*")


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", " ", s))


def nums(s):
    return Counter(n.replace(",", "") for n in NUM.findall(text(s)))


def articles(s):
    return re.findall(r'<article class="sub" id="([^"]+)">(.*?)</article>', s, re.S)


def block(body, pat):
    m = re.search(pat, body, re.S)
    return m.group(0) if m else None


def check(sid):
    old = (ROOT / "fragments_v1" / f"{sid}.html").read_text()
    new = (ROOT / "fragments" / f"{sid}.html").read_text()
    errs, warns = [], []
    ho = re.search(r"<section[^>]*>", old).group(0)
    hn = re.search(r"<section[^>]*>", new)
    if not hn or hn.group(0) != ho:
        errs.append("section tag changed")
    g_old = block(old, r'<table class="glance">.*?</table>')
    g_new = block(new, r'<table class="glance">.*?</table>')
    if g_old != g_new:
        errs.append("glance table changed")
    ao, an = articles(old), articles(new)
    if [a for a, _ in ao] != [a for a, _ in an]:
        errs.append(f"article ids/order differ: {[a for a,_ in an]}")
    for (aid, bo), (_, bn) in zip(ao, an):
        for name, pat in [("stats", r'<dl class="stats">.*?</dl>'), ("P&L", r'<div class="pl">(?:(?!<ul).)*')]:
            if block(bo, pat) != block(bn, pat):
                errs.append(f"{aid}: {name} block changed")
        missing = nums(bo) - nums(bn)
        gone = sorted(k for k in missing if k not in nums(bn))
        if gone:
            errs.append(f"{aid}: numbers missing from the rewrite: {gone}")
        elif missing:
            warns.append(f"{aid}: some numbers appear fewer times (fine if a repeat was merged): {dict(missing)}")
        for cls in ["what", "players", "probe"]:
            if f'class="{cls}"' in bo and f'class="{cls}"' not in bn:
                errs.append(f"{aid}: lost <p class=\"{cls}\">")
        wo, wn = len(text(bo).split()), len(text(bn).split())
        if wn < wo * 0.9:
            warns.append(f"{aid}: shorter ({wo} -> {wn} words)")
        if wn > wo * 1.3:
            warns.append(f"{aid}: much longer ({wo} -> {wn} words)")
        t = text(bn)
        tildes = t.count("~") - text(block(bn, r'<dl class="stats">.*?</dl>') or "").count("~") - text(block(bn, r'<table class="glance">.*?</table>') or "").count("~")
        if tildes > 2:
            warns.append(f"{aid}: {tildes} '~' left in prose")
    head_o = old.split('<article', 1)[0]
    head_n = new.split('<article', 1)[0]
    miss = [k for k in nums(head_o) if k not in nums(head_n)]
    if miss:
        errs.append(f"sector header: numbers missing: {miss}")
    for t in TAGS:
        o = len(re.findall(rf"<{t}[\s>]", new))
        c = new.count(f"</{t}>")
        if o != c:
            errs.append(f"unbalanced <{t}>: {o} open, {c} close")
    if re.search(r"&(?!amp;|lt;|gt;|quot;|#\d+;|[a-z]+;)", new):
        errs.append("bare & found (escape as &amp;)")
    wo, wn = len(text(old).split()), len(text(new).split())
    return errs, warns, wo, wn


def main():
    ok = True
    for sid in sys.argv[1:]:
        errs, warns, wo, wn = check(sid)
        for e in errs:
            print(f"ERROR {sid}: {e}")
        for w in warns:
            print(f"warn  {sid}: {w}")
        print(f"{sid}: words {wo} -> {wn}")
        ok = ok and not errs
    print("OK" if ok else "FIX ERRORS")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
