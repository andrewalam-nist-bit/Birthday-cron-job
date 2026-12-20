# Fragment spec — US industry primer (mega-cap PE interview prep)

You are writing ONE HTML fragment file per sector you are assigned, into
`/home/user/Birthday-cron-job/pe-prep/fragments/<sector-id>.html`.
The assembler concatenates fragments into a styled page. Do NOT write <html>, <head>,
<style>, <script>, or inline styles other than the `--w` custom property described below.

Reader: a strong candidate preparing for mega-cap private equity interviews (Bain Capital,
KKR, Blackstone, Apollo, Carlyle, TPG, Warburg…). They want granular, expert-level industry
understanding: how each industry makes money, the shape of all three financial statements,
KPIs, valuation, drivers, players, competitive dynamics, and what a PE investor cares about.
Write like a senior associate's personal notes: dense, specific, numerate, no filler,
no marketing language. Every sentence must teach something.

## Accuracy rules
- Figures are typical / through-cycle ranges for US public comps and PE deals. Use "~" or
  ranges. Never invent precise statistics you are unsure of. Market sizes: say "about".
- Players: name real companies (public leaders and notable PE-owned or PE-backed ones, with
  sponsor where you are confident). Knowledge is as of mid-2026; avoid claims about deals you
  are unsure closed. Where ownership recently changed and you are confident, reflect it
  (e.g. Walgreens taken private by Sycamore 2025; Capital One closed Discover 2025;
  Chevron closed Hess 2025; HPE closed Juniper 2025; Synopsys closed Ansys 2025;
  Mars closed Kellanova 2025). If unsure, omit rather than guess.
- No emoji. Sentence-case headings. Use en dash for ranges (25–35%) and "x" for multiples (12x).
- Escape & as &amp; and < > in text.

## Sector fragment structure (exact)

```html
<section class="sector" id="SECTOR-ID" data-name="Technology" data-line="blue">
  <div class="sec-head">
    <h2>Technology</h2>
    <p class="lede">Two to three sentences: what the sector is, why it matters to mega-cap PE,
      and its defining economic trait.</p>
    <div class="sec-grid">
      <div>
        <h3>What defines the sector</h3>
        <ul>
          <li><b>Short bold point.</b> 1–3 sentences.</li>
          … 5–7 bullets: revenue models, margin structure, capital intensity, cyclicality,
          regulation, consolidation, secular themes …
        </ul>
      </div>
      <div>
        <h3>How private equity plays it</h3>
        <ul>
          <li><b>…</b> … 4–6 bullets: favoured sub-sectors, classic theses (buy-and-build,
          take-private, carve-out, pricing), leverage norms, landmark deals with sponsor,
          what kills deals in this sector.</li>
        </ul>
      </div>
    </div>
    <h3>Sub-industries at a glance</h3>
    <div class="scroll"><table class="glance">
      <thead><tr><th>Sub-industry</th><th>Revenue model</th><th>EBITDA margin</th><th>Capex / revenue</th><th>Valuation</th><th>Watch</th></tr></thead>
      <tbody>
        <tr><td><a href="#SUB-ID">Name</a></td><td>short</td><td>25–35%</td><td>2–4%</td><td>15–25x EBITDA</td><td>short</td></tr>
        …one row per sub-industry, same order as below…
      </tbody>
    </table></div>
  </div>

  <article class="sub" id="SUB-ID">
    <h3>Sub-industry name</h3>
    <p class="what">3–5 sentences: what these companies sell, to whom, how they get paid
      (unit of revenue, recurring vs transactional, contract length, pricing mechanism),
      and the one economic idea that explains the industry.</p>

    <dl class="stats">
      <div><dt>Gross margin</dt><dd>75–80%</dd></div>
      <div><dt>EBITDA margin</dt><dd>25–40%</dd></div>
      <div><dt>Capex / revenue</dt><dd>1–3%</dd></div>
      <div><dt>Cash conversion</dt><dd>85–95%</dd></div>
      <div><dt>Working capital</dt><dd>Negative</dd></div>
      <div><dt>Cyclicality</dt><dd>Low</dd></div>
      <div><dt>Typical valuation</dt><dd>18–30x EBITDA</dd></div>
      <div><dt>LBO leverage</dt><dd>5–7x</dd></div>
    </dl>
    <!-- EXACTLY these 8 dt labels, in this order. dd values ≤ 22 characters.
         Cash conversion = (EBITDA − capex) / EBITDA. Working capital = Negative / Low / Moderate / High (or "Heavy (inventory)").
         Cyclicality = Low / Moderate / High / Very high (may add a word, e.g. "High (housing)").
         Typical valuation: the primary metric, e.g. "10–14x EBITDA", "1.0–1.6x TBV", "12–16x P/E", "4–6% cap rate", "5–9x ARR".
         LBO leverage: typical senior debt / EBITDA in a sponsor deal, or "n/a (regulated)" / "Rarely LBO'd". -->

    <div class="three">
      <div>
        <h4>Income statement</h4>
        <p class="per">Illustrative, per $100 of revenue</p>
        <div class="pl">
          <div class="r"><span>Revenue</span><i style="--w:100"></i><b>100</b></div>
          <div class="r c"><span>Cost of revenue (hosting, support)</span><i style="--w:22"></i><b>22</b></div>
          <div class="r t"><span>Gross profit</span><i style="--w:78"></i><b>78</b></div>
          <div class="r c"><span>Sales &amp; marketing</span><i style="--w:30"></i><b>30</b></div>
          <div class="r c"><span>R&amp;D</span><i style="--w:18"></i><b>18</b></div>
          <div class="r c"><span>G&amp;A</span><i style="--w:8"></i><b>8</b></div>
          <div class="r t"><span>EBITDA (adj., pre-SBC)</span><i style="--w:28"></i><b>28</b></div>
        </div>
        <!-- 5–9 rows. class "r" = row, add "c" for a cost line, "t" for revenue/subtotal/profit lines.
             --w is the bar width, 0–100, equal to the number shown. The numbers must add up.
             Revenue row has no c/t modifier. Last row is the profit line the industry is judged on
             (EBITDA, EBITDAR, four-wall EBITDA, pre-tax income for banks/insurers, etc.). For financials,
             use the industry's real lines (net interest income, fees, provisions, losses, expenses, …). -->
        <ul>
          <li>3–5 bullets on revenue recognition quirks, what drives gross margin, operating leverage,
            the adjustments sponsors make to EBITDA (SBC, capitalised software, rent, one-offs), D&amp;A, interest, tax.</li>
        </ul>
      </div>
      <div>
        <h4>Cash flow statement</h4>
        <ul>
          <li>4–6 bullets: maintenance vs growth capex, working-capital behaviour (and how it moves in
            growth vs downturn), cash taxes, leases, FCF conversion and seasonality, capital allocation
            (dividends, buybacks, M&amp;A).</li>
        </ul>
      </div>
      <div>
        <h4>Balance sheet</h4>
        <ul>
          <li>4–6 bullets: the defining assets and liabilities (inventory, receivables, PP&amp;E,
            goodwill, deferred revenue, reserves, deposits, regulated rate base, leases),
            typical leverage, off-balance-sheet items, what to diligence.</li>
        </ul>
      </div>
    </div>

    <div class="two">
      <div>
        <h4>Metrics that matter</h4>
        <ul class="kpi">
          <li><b>Metric name</b> what it is, a good vs bad level, and why it matters.</li>
          … 5–8 KPIs specific to the industry …
        </ul>
      </div>
      <div>
        <h4>Valuation</h4>
        <p>How it is valued and why that metric; typical ranges and what separates premium from
          discount names; precedent / take-private multiples where helpful; sum-of-the-parts or
          NAV quirks.</p>
        <h4>Key drivers</h4>
        <ul><li>4–6 bullets: demand, pricing, costs, regulation, secular trends, with direction.</li></ul>
      </div>
    </div>

    <h4>Players and competitive dynamics</h4>
    <p class="players"><b>Leaders:</b> Company A, Company B, … <b>PE-backed / private:</b> Company X (Sponsor), …</p>
    <p>One or two paragraphs: market structure (concentrated vs fragmented), basis of competition,
      moats, share shifts, disruption threats, pricing power, recent consolidation.</p>

    <div class="pe">
      <h4>Private equity lens</h4>
      <ul>
        <li>3–5 bullets: the investment thesis that works, value-creation levers, typical exit,
          key diligence questions, the risks that sink deals.</li>
      </ul>
    </div>
    <p class="probe"><b>Interviewers probe:</b> two or three sharp questions an interviewer might ask
      about this industry, each followed by a one-line answer.</p>
  </article>

  … next article …
</section>
```

Length: each sub-industry article ~650–900 words of visible text. Be granular, not generic:
the IS/CF/BS sections must differ meaningfully between industries.

When done, reply with only: the file path(s), the number of articles written per sector, and any
facts you were unsure about and left out.
