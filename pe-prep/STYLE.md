# Rewrite brief: make the industry primer read naturally

The primer (`pe-prep/fragments/*.html`) was written as dense, telegraphic analyst notes. The
owner says the content is good but wants it to **read more naturally, in plain natural
language**, and wants **every metric kept**. Your job is a prose rewrite, not a content edit.

Reader: a smart candidate preparing for private equity interviews who is not yet an industry
expert. Write like a sharp senior colleague explaining the industry over coffee: clear,
confident, complete sentences that flow, with the jargon explained as it comes up.

## Keep exactly (do not touch at all)
- The HTML structure: every element, class, id, attribute and the order of blocks.
- The whole `<dl class="stats">…</dl>` block of every article, byte for byte.
- The whole `<div class="pl">…</div>` P&L block of every article, byte for byte.
- The whole `<table class="glance">…</table>` of the sector header, byte for byte.
- `<p class="per">` captions, all `<h2>`, `<h3>`, `<h4>` headings.
- The section tag, article tags and ids.

## Keep every fact
- Every number, range, percentage, multiple, ratio, dollar amount, year and date.
- Every company, sponsor, deal, regulation, metric name and KPI threshold.
- Do not add new facts, numbers, companies or deals. Do not drop any. If a sentence is hard to
  phrase naturally, keep its facts and split it into two sentences.

## How to rewrite the prose (paragraphs, bullets, KPI items, players paragraph, probe)
- Full sentences with a subject and a verb. No sentence fragments, no "label: fragment" shorthand
  such as "The one idea:", "Diligence:", "Capital allocation:", "Seasonality:". Turn them into
  sentences: "The key idea is…", "In diligence, check…", "Most cash goes back to shareholders…".
- Explain abbreviations the first time they appear in each article, e.g. "average unit volume
  (AUV)", "remaining performance obligations (RPO)", "next-twelve-months (NTM) revenue".
  EBITDA, P&amp;L, capex, M&amp;A, PE, SaaS, IPO, US do not need spelling out.
- In running prose write "about" or "roughly" instead of "~", "for example" instead of "e.g.",
  "versus" instead of "vs", "divided by" or "per" instead of "/" (keep "/" inside formulas you
  set off, and keep "÷" in formulas). Keep en dashes in ranges (25–35%) and "x" for multiples.
- Avoid chains of semicolons and stacked parentheses. One parenthetical per sentence at most.
- Vary sentence length. Lead with the point, then the reason or the number.
- Bulleted lists stay bulleted (the layout depends on them), but each bullet is one to three
  complete sentences. Bold lead-ins stay short and end with a full stop, then a full sentence
  follows: `<li><b>Unit economics drive everything.</b> A fast-casual restaurant that…</li>`.
- KPI items: `<li><b>Same-store sales.</b> Sales growth at restaurants open at least a year,
  split into traffic and average check. When comps rise on check while traffic falls, price has
  outrun value.</li>`
- Players paragraph `<p class="players">`: keep the two bold labels and the full lists of names;
  you may write "<b>Leaders:</b> A, B and C." and "<b>Backed by private equity:</b> X (Sponsor)…".
- Probe paragraph `<p class="probe">`: keep `<b>Interviewers probe:</b>` (or change the label to
  `<b>What interviewers ask:</b>`) and write each question in quotes followed by a natural
  one- or two-sentence answer.
- Length: similar to the original, up to about 15% longer. Do not pad.
- British or American spelling: keep whichever the fragment already uses consistently.
- Escape & as &amp; and < > in text. No emoji. No inline styles beyond the existing `--w`.

## Example

Before:
`<li>Diligence: RPO and contract terms (termination for convenience, price caps), customer concentration, multi-year prepayments that flatter cash, and data-residency obligations.</li>`

After:
`<li>In diligence, start with remaining performance obligations (RPO), the contracted revenue not yet recognised, and read the contracts behind it: can customers terminate for convenience, and are renewal price rises capped? Then check customer concentration, whether multi-year prepayments are flattering cash flow, and any data-residency obligations.</li>`

Before:
`<li><b>AUV</b> (average unit volume): sales per restaurant per year; the base of unit economics.</li>`

After:
`<li><b>Average unit volume (AUV).</b> Annual sales per restaurant, the starting point for all unit economics.</li>`

## Process
1. Read the original fragment(s) assigned to you in `pe-prep/fragments_v1/` (the frozen copy).
2. Write the rewritten fragment to `pe-prep/fragments/<sector-id>.html`, replacing the file.
   Large files can be written in two or three parts (Write the first part, then append with a
   Bash heredoc), but the final file must be one complete, valid fragment.
3. Run `python3 pe-prep/check_rewrite.py <sector-id>` and fix everything it reports until it
   prints `OK`. It checks that the stats, P&amp;L and glance blocks are unchanged, ids and order
   match, tags balance, and every number in the original prose still appears.
4. Reply with only: the file path, the checker's final output, and the before/after word count.
