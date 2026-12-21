# Brief: market sizes with sources, granular income statements and cash flow walks

The industry primer (`pe-prep/fragments/<sector>.html`, 11 sectors, 95 sub-industries) is used
for private equity interview prep. The owner asked for three additions to every industry:

1. **An estimated US industry size, with cited sources**, for each sector and each sub-industry.
2. **A more granular income statement**: split costs into their real components, with sales and
   marketing, R&amp;D and G&amp;A on separate lines, and continue below EBITDA to net income.
3. **A more granular cash flow breakdown**: a walk from EBITDA to free cash flow.

You write these into a separate file per sector; the build script inserts them into the page.
Do not edit anything in `fragments/`, `fragments_v1/` or `winds/`.

## Output: `pe-prep/detail/<sector-id>.html`

First a size block for the sector, then for each article (in fragment order) three blocks:
a size block, an income statement block and a cash flow block, each keyed by `data-for`.

```html
<div class="size" data-for="tech" data-short="about $2.1tn">
  <p class="fig"><b>About $2.1 trillion</b> of US revenue, 2024</p>
  <p>One or two sentences: what is counted (scope and measure: revenue, spending, premiums,
    assets…), how it splits or overlaps with other sectors, and growth if known.</p>
  <p class="src">Sources: <a href="https://…">Publisher, title or dataset (year)</a>; <a href="https://…">…</a></p>
</div>

<div class="size" data-for="tech-saas" data-short="about $200bn">…same structure…</div>

<div class="pl" data-for="tech-saas">
  <div class="r"><span>Revenue</span><i style="--w:100"></i><b>100</b></div>
  <div class="r s"><span>Subscription</span><i style="--w:90"></i><b>90</b></div>
  <div class="r s"><span>Professional services</span><i style="--w:10"></i><b>10</b></div>
  <div class="r c"><span>Hosting and infrastructure</span><i style="--w:9"></i><b>9</b></div>
  <div class="r c"><span>Customer support and success</span><i style="--w:6"></i><b>6</b></div>
  <div class="r c"><span>Services delivery staff</span><i style="--w:7"></i><b>7</b></div>
  <div class="r t"><span>Gross profit</span><i style="--w:78"></i><b>78</b></div>
  <div class="r c"><span>Sales and marketing</span><i style="--w:28"></i><b>28</b></div>
  <div class="r c"><span>Research and development</span><i style="--w:17"></i><b>17</b></div>
  <div class="r c"><span>General and administrative</span><i style="--w:8"></i><b>8</b></div>
  <div class="r t"><span>Adjusted EBITDA</span><i style="--w:25"></i><b>25</b></div>
  <div class="r c"><span>Stock-based compensation</span><i style="--w:12"></i><b>12</b></div>
  <div class="r c"><span>Depreciation and amortisation</span><i style="--w:4"></i><b>4</b></div>
  <div class="r t"><span>Operating income (EBIT)</span><i style="--w:9"></i><b>9</b></div>
  <div class="r c"><span>Interest expense</span><i style="--w:1"></i><b>1</b></div>
  <div class="r c"><span>Income tax</span><i style="--w:2"></i><b>2</b></div>
  <div class="r t"><span>Net income</span><i style="--w:6"></i><b>6</b></div>
</div>

<div class="pl cf" data-for="tech-saas">
  <div class="r t"><span>Adjusted EBITDA</span><i style="--w:25"></i><b>25</b></div>
  <div class="r c"><span>Cash taxes</span><i style="--w:2"></i><b>-2</b></div>
  <div class="r c"><span>Cash interest</span><i style="--w:1"></i><b>-1</b></div>
  <div class="r g"><span>Increase in deferred revenue</span><i style="--w:4"></i><b>+4</b></div>
  <div class="r c"><span>Receivables and other working capital</span><i style="--w:1"></i><b>-1</b></div>
  <div class="r c"><span>Capex: servers, offices</span><i style="--w:2"></i><b>-2</b></div>
  <div class="r c"><span>Capitalised software development</span><i style="--w:3"></i><b>-3</b></div>
  <div class="r t"><span>Free cash flow</span><i style="--w:20"></i><b>20</b></div>
</div>
```

## Rules for the income statement block (`div.pl`)
- Per $100 of revenue, the same basis as the existing P&amp;L in the article. Read the article's
  existing `<div class="pl">` first: **every subtotal value in it (class `t`) must appear again as
  a `t` row with the same value in your version**, so gross profit, EBITDA (or the industry's
  profit line, such as four-wall EBITDA or pre-provision profit) stay identical and the article's
  text remains consistent. You split its cost lines into components that sum to the original.
- Row classes: first row `r` is total revenue (100). `r s` rows are optional informational
  splits shown indented (revenue mix, or the parts of a cost); they are not part of the
  arithmetic. `r c` rows are costs (positive numbers) that are subtracted. `r t` rows are
  subtotals and must equal the running total (revenue minus every `c` row so far). A subtotal can
  be negative (show `-3`).
- Always separate **sales and marketing (or selling), R&amp;D (where the industry spends on it;
  omit only if truly negligible), and G&amp;A** on their own lines. Split cost of goods into 2–4
  real components (materials, direct labour, freight, plant overhead, hosting, claims, food,
  occupancy, royalties… whatever is right for the industry).
- Continue below EBITDA: stock-based compensation where material, depreciation and amortisation,
  operating income (EBIT), interest expense at a typical public-company debt level, income tax
  (about 21–25% of pre-tax income unless the industry differs), and net income. You may add a
  pre-tax income `t` row.
- Typically 12–20 rows. Whole numbers, or one decimal where a line is under 1. Bar width `--w` =
  the absolute value of the number shown.
- Financials and insurers: use their real lines (net interest income and fees as `s` splits of
  revenue, compensation and benefits, technology and occupancy, other expenses, provisions or
  claims, pre-tax income, tax, net income), keeping the original `t` values.

## Rules for the cash flow block (`div.pl.cf`)
- Per $100 of revenue. First row is a `t` row: the article's EBITDA-type profit line (the same
  value as in the income statement). For banks and insurers start from net income and walk
  capital instead (dividends, buybacks, capital retained to fund growth).
- `r c` rows are cash outflows, shown with a minus sign (`-3`). `r g` rows are inflows, shown with
  a plus sign (`+4`), for example negative working capital releasing cash or a deferred-revenue
  build. `r t` rows equal the running total. Last row is free cash flow (or capital retained).
- Show cash taxes, cash interest, working capital (split into its main parts where they differ:
  inventory, receivables, payables, deferred revenue), maintenance capex and growth capex
  separately, plus industry-specific items such as capitalised software, lease payments,
  pre-opening costs, reserve releases or acquisitions-as-normal-course only where relevant.
- Keep it consistent with the article's stats panel: total capex within the stated
  "Capex / revenue" range (or say in the label what is extra, like capitalised software), and
  cash taxes and interest roughly consistent with your income statement.
- Typically 7–11 rows.

## Rules for size blocks (`div.size`)
- One per sector (`data-for` = sector id) and one per article id.
- `data-short`: the headline in at most 18 characters, for example `about $200bn`, `about $1.5tn`,
  `about $24tn assets`. The `fig` line states the figure, the measure and the year.
- **Measure what the industry actually is**: annual US revenue for most; for banks you may give
  total assets plus annual revenue; for insurers written premiums; for asset managers assets
  under management plus revenue; for real estate the property value plus annual NOI or rent.
  Prefer the latest year available (2023–2025).
- **Cite real sources only.** Use the WebSearch tool to find and confirm each figure and its URL.
  Prefer primary sources: US Census Bureau (Annual Retail Trade Survey, Service Annual Survey,
  Annual Survey of Manufactures, Economic Census), BEA GDP by industry, CMS National Health
  Expenditure data, EIA, FDIC, Federal Reserve, NAIC, ICI, SIFMA, BLS, USGS; then trade
  associations (SIA, SEMI, IAB, RIAA, ESA, AGA, National Restaurant Association, ACC, AAR, ATA,
  AHA, NAR, NAREIT, AF&amp;PA and similar); then reputable research firms (Gartner, IDC) or company
  filings. Name the publisher, the dataset or report, and its year in the link text.
- **Never invent a source, a title or a URL.** If you cannot confirm a URL, cite the publisher and
  dataset without a link only if you are certain it exists. If no source supports a figure, label
  it plainly: `Estimate based on …` (for example the US revenue of the leading companies named
  in the article, from their annual reports) and give the basis. At least one `<a href>` per
  block is expected; blocks without one must start the src line with "Basis:".
- When sources disagree, say so in a short clause and give the range. Keep the sector figure
  consistent with its sub-industries (it need not be their sum, since scopes overlap, but explain
  overlaps briefly).

## Style
Natural, plain language, full sentences (the owner asked for natural language earlier): no "~"
(write "about"), no "e.g.", no "vs". Escape &amp; as `&amp;amp;` in text and in link text. No emoji,
no inline styles other than `--w`, no classes other than those shown above.

## Process
1. Read your sector fragment(s) in `pe-prep/fragments/` (the current, rewritten version).
2. Research sizes with WebSearch (standard mode; batch several searches per turn).
3. Write `pe-prep/detail/<sector-id>.html` (Write tool; append with Bash heredocs if long).
4. Run `python3 pe-prep/check_detail.py <sector-id>` and fix everything until it prints `OK`.
5. Reply with only: the file path(s), the checker's final output, and a list of any sizes that
   rest on an estimate rather than a published source.
