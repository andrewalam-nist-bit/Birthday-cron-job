# Brief: add tailwinds and headwinds to the industry primer

The primer (`pe-prep/fragments_v1/<sector>.html`, frozen reference copies) covers 11 sectors and
95 sub-industries. The owner wants **tailwinds and headwinds added for every industry in the
list**. You write them into a separate file per sector; the build script inserts them into the
page. Do not edit any file in `fragments/` or `fragments_v1/`.

## Output: one file per sector, `pe-prep/winds/<sector-id>.html`

The file contains one block for the sector as a whole, then one block per sub-industry article,
in the same order as the articles in the fragment, keyed by `data-for` = the sector id or the
article id exactly as it appears in the fragment.

```html
<div class="winds" data-for="tech">
  <div class="tail">
    <h4>Tailwinds</h4>
    <ul>
      <li><b>Short phrase naming the force.</b> One or two full sentences: what is happening, the
        mechanism by which it helps, and which companies or business models benefit most.</li>
      …
    </ul>
  </div>
  <div class="head">
    <h4>Headwinds</h4>
    <ul>
      <li><b>…</b> …</li>
    </ul>
  </div>
</div>

<div class="winds" data-for="tech-saas">
  …same structure…
</div>
```

- Sector block (`data-for="<sector-id>"`): 3–4 tailwinds and 3–4 headwinds for the whole sector.
- Each sub-industry block (`data-for="<article-id>"`): 3–5 tailwinds and 3–5 headwinds.
- Use exactly the markup above: `div.winds > div.tail + div.head`, each with an `h4` and a `ul`.
  No other classes, no inline styles, no emoji. Escape & as &amp;.

## What good looks like
- **Current and forward-looking.** These are the forces acting on the industry now and over the
  next two to three years (2026–2028), as an investor underwriting a deal today would see them:
  AI adoption and disruption, interest rates and the cost of debt, tariffs and trade policy,
  reshoring, power and data-centre demand, labour supply and wage inflation, immigration,
  demographics and ageing, GLP-1 drugs, consumer health by income band, government spending and
  policy (for example the 2025 budget reconciliation law's changes to Medicaid and clean-energy
  credits), regulation and antitrust, commodity prices, housing turnover, defence budgets,
  consolidation and capital-markets conditions. Pick what genuinely matters for each industry.
- **Specific, not generic.** "Rates are high" is weak. "Higher-for-longer mortgage rates keep
  existing-home turnover near 30-year lows, which suppresses demand for furniture and flooring
  that follows a move" is good. Name the mechanism and who wins or loses.
- **Balanced and honest.** Every industry has real headwinds, including ones that are fashionable
  to ignore. Headwinds and tailwinds can concern the same force when it cuts both ways (say so).
- **Consistent with the article.** Read the sub-industry's article first. Do not contradict its
  numbers. Do not simply restate its "Key drivers" list; go further, more current and more
  pointed. You may reuse a figure from the article.
- **Accuracy.** Your knowledge runs to about mid-2026. Quantify only when confident and say
  "about" for approximate figures. For recent policy, deals or court cases you are not sure
  about, describe the direction ("proposed", "under review") or leave them out. Do not invent
  statistics.

## Style (the owner asked for natural language)
Write like a sharp senior colleague explaining the industry: full sentences with a subject and a
verb, no "label: fragment" shorthand, no "~" (write "about"), no "e.g." (write "for example"),
no "vs" (write "versus"), at most one parenthetical per sentence, and spell out abbreviations on
first use in each block (EBITDA, P&amp;L, capex, M&amp;A, PE, AI, US need no spelling out). Bold
lead-ins are short phrases ending in a full stop.

## Process
1. Read the fragment(s) assigned to you in `pe-prep/fragments_v1/`.
2. Write `pe-prep/winds/<sector-id>.html` for each (Write tool; append with a Bash heredoc if long).
3. Check: every article id in the fragment has exactly one block, plus the sector block; tags
   balance; counts are within the ranges above. A quick script is fine, for example:
   `python3 -c "import re,sys;f=open('pe-prep/fragments_v1/X.html').read();w=open('pe-prep/winds/X.html').read();ids=['X']+re.findall(r'<article class=\"sub\" id=\"([^\"]+)\"',f);got=re.findall(r'data-for=\"([^\"]+)\"',w);print(ids==got, set(ids)^set(got))"`
4. Reply with only: the file paths, the number of blocks per file, and any facts you left out
   because you were unsure.
