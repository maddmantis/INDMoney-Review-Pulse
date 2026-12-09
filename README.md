# INDMoney Review Pulse

An AI workflow, built in **n8n**, that turns 12 weeks of public Google Play reviews of the INDmoney app into:

1. a **weekly product pulse** (≤ 250 words) for the product team: top 3 themes, real user quotes, a key observation and 3 action ideas, and
2. a **fee explainer** for customers: ≤ 6 neutral, facts-only bullets about the fee users are most confused about, with 2 official source links and a "Last checked" date.

Nothing leaves the workflow until **a human approves it**. After approval, the workflow appends the entry to a Google Doc log and creates a Gmail **draft** (never sent automatically).

> Milestone 5, RAGs & Context Engineering (NextLeap Product Manager Fellowship). Same product as Milestone 4: INDmoney.

---

## Links

| | |
|---|---|
| **Live prototype (n8n form)** | https://armyla.app.n8n.cloud/form/fee6c081-1ec0-4856-9288-9d80ea3fae7b |
| **Demo video (≤ 3 min)** | added after the final recording |
| **Google Doc log (view only)** | https://docs.google.com/document/d/1ZuCTDl3B0TDREInjK4mXD0cYsZcVNp6Oh4iceos9s0U/edit?usp=sharing |
| **Workflow file** | [`workflow/INDMoney_Review_Pulse.json`](workflow/INDMoney_Review_Pulse.json) |

---

## How it works

```mermaid
flowchart LR
  A[Upload reviews CSV<br/>n8n form] --> B[Code: Prepare<br/>number every review]
  B --> C[AI: Themes<br/>≤5 themes, label every review,<br/>pick quote numbers, tag fee mentions]
  C --> D[Code: Check<br/>count, rank top 3, trend,<br/>copy exact quotes]
  D --> E[AI: Fee Issue<br/>group fee complaints,<br/>pick ONE confusion]
  E --> F[AI: Weekly Pulse<br/>words only] --> G[Code: Build Pulse<br/>insert numbers, ≤250 words]
  G --> H[Fee Facts<br/>official text only] --> I[AI: Fee Explainer] --> J[Code: Build Explainer<br/>number + advice checks]
  J --> K{Human approval<br/>2 decisions + comments}
  K -->|both approved| L[Google Doc: append entry] --> M[Gmail: create draft]
  K -->|a piece rejected| N[AI: Revise that piece<br/>max 2 rewrites] --> K
```

**Design principle: code prepares → AI judges → code verifies.**
The AI does what needs judgement (naming themes, labelling reviews, picking the fee issue, writing). Code does everything that must be exact: numbering, counting, ranking, trends, copying quotes word for word, word limits, and checking every number against its source.

| Step | Node(s) | What it does |
|---|---|---|
| 1 | On form submission → Extract from File | Upload the reviews CSV (951 rows for 14 Sep – 6 Dec 2026). |
| 2 | Code: Prepare | Numbers every review (1…951) so later steps refer to reviews by number. |
| 3 | AI: Themes (Gemini 3.8 Flash) | Defines ≤ 5 themes, assigns **every** review to one (theme 0 = generic/too short), picks quote candidates by number, tags every fee mention as complaint / confusion / praise / neutral. |
| 4 | Code: Check | Counts labels (coverage 100%), ranks the top 3, computes the trend (last 2 weeks vs earlier), copies quotes **verbatim** by review number. |
| 5 | AI: Fee Issue | Groups the fee complaints by underlying charge and picks the one users most often complain about or misunderstand, plus the questions they are effectively asking. Guard: fewer than 5 reviews → no fee issue is invented. |
| 6 | AI: Weekly Pulse → Code: Build Pulse | The AI writes only short phrases (no numbers allowed); code inserts every number and enforces ≤ 250 words. |
| 7 | Fee Facts → AI: Fee Explainer → Code: Build Explainer | Explainer written **only** from facts copied from 2 official INDmoney pages. Code checks every number appears (as a whole number) in the cited source, flags advice wording, keeps ≤ 6 bullets, adds links and "Last checked". |
| 8 | Code: Approval Page → Form: Approval | The approval page (see below). |
| 9 | Code: Prepare Output → Google Docs → Gmail | Runs only after approval. |
| 10 | Code: Revision Check → AI: Revise → Code: Apply Revision | Reject path: rewrites only the rejected piece using the reviewer's comment, at most 2 times. |

---

## Where approval happens

After the analysis, the **same browser tab** that uploaded the CSV shows an **approval page** (`Form: Approval` node). It contains:

- the weekly pulse and the fee explainer, each with a ✅ / ⚠️ line showing whether the automatic checks passed;
- **two separate decisions** (Approve / Reject): one for the pulse, one for the explainer;
- a comment box for each.

What happens next (`If: Both approved?`):

- **Both approved** → the entry is appended to the Google Doc and a Gmail draft is created. The draft has no recipient and is **never sent automatically**; a person sends it.
- **Either rejected** → only the rejected piece is rewritten using the comment, and the page comes back ("Revision 1 of 2"). Rewrites may reword text but **may not add, change or remove any number**; a violation shows ⚠️ on the page. After 2 rewrites, a third rejection stops the run and nothing is saved.

---

## Which fee issue, and why

**Brokerage.** In the 14 Sep – 6 Dec 2026 reviews, brokerage was the largest group of fee complaints (10 reviews; review numbers 401, 431, 579, 614, 687, 700, 716, 781, 847, 877 in the sample). Users were confused about:

- why different users pay different brokerage per F&O order (₹5 vs ₹20);
- whether INDmoney is brokerage-free;
- what else is charged per order on top of brokerage.

The explainer answers these from two official sources: the **Indian stocks pricing page** (standard brokerage, statutory charges listed separately) and the **₹5 F&O offer terms** (only for new clients onboarded 1 Aug – 31 Dec 2025, can be withdrawn; standard tariff applies afterwards). Questions the official pages do not answer (order-modification fees, US-stocks minimum brokerage) are deliberately left out.

The `Fee Facts` node only covers brokerage. If a different period's main fee issue is something else (in a robustness test on Jun–Sep 2026 it was US-stocks remittance charges), the workflow **stops with a clear message** instead of writing an explainer from the wrong facts.

---

## Output

The Google Doc entry contains exactly the fields from the brief:
`date`, `top_themes`, `weekly_pulse`, `identified_fee_issue`, `explanation_bullets`, `source_links` (plus approval time and "Last checked").

Samples from a test run on 9 Dec 2026 are in [`samples/`](samples/):
- [`weekly_pulse.md`](samples/weekly_pulse.md)
- [`fee_explainer.md`](samples/fee_explainer.md)
- [`doc_entry.md`](samples/doc_entry.md)
- [`email_draft.md`](samples/email_draft.md)

Screenshots of the approval page, Google Doc and Gmail draft: [`screenshots/`](screenshots/).

**Results (14 Sep – 6 Dec 2026, 951 reviews):** 100% of reviews labelled; 403 raise a specific topic. Top themes: Portfolio Tracking & UI Experience (103 reviews, 25.6%), App Stability & Technical Glitches (92, 22.8%), Trading Execution & Charting Tools (85, 21.1%). Biggest change: Customer Support & Account Management, 15.5% → 22.6% of specific reviews in the last 2 weeks (14 of 62 reviews, flagged as a small sample).

---

## How to run

### Option A: use the live prototype
1. Open the live prototype link above.
2. Upload a reviews CSV (for example [`reviews_sample.csv`](reviews_sample.csv), or a full 12-week file collected with the script below).
3. Wait about 1–3 minutes; the approval page appears in the same tab.
4. Approve or reject each piece.

Note: the live link runs on free-tier Gemini quotas (the theme step allows 20 requests a day) and on the author's n8n trial. If it fails, see the demo video. Approved runs write to the author's Google Doc and Gmail drafts.

### Option B: run it in your own n8n
1. **Collect reviews:** run [`scripts/collect_reviews.py`](scripts/collect_reviews.py) in Google Colab (set `END_DATE` and `WEEKS`). It downloads a CSV with `review_id, date, rating, lang, text, words`, with emails and phone numbers removed.
2. **Import the workflow:** in n8n, *Workflows → Import from file* → `workflow/INDMoney_Review_Pulse.json`.
3. **Add credentials** (not included in the file):
   - Google Gemini API key (free from Google AI Studio) on all Gemini model nodes;
   - Google Docs and Gmail (n8n's "Sign in with Google").
4. **Create a Google Doc** for the log and paste its URL into `Code: Prepare Output` (`DOC_URL`) and `Google Docs: Append Entry`.
5. **Check the fee facts:** open both official pages, confirm the facts in `Fee Facts` and update `checked_on`.
6. Click **Execute workflow**, upload the CSV, and approve on the page that appears.

**Models (all free tier):** Gemini 3.8 Flash for themes (fallback Gemini 3.5 Flash); Gemini 3.5 Flash Lite for the writing steps (fallback Gemini 3.1 Flash Lite). Every AI step uses a Structured Output Parser, retries and a fallback model.

---

## Checks built in

| Risk | Check |
|---|---|
| AI miscounts themes | AI only labels; code counts and ranks. Coverage % reported. |
| Invented or altered quotes | AI picks review numbers; code copies the exact text. |
| Invented numbers in the pulse | AI writes no numbers; code inserts them all. Rewrites may not add, change or remove numbers. |
| Wrong facts in the explainer | Only official text is given to the AI; every number must appear as a whole number in the cited source. |
| Advice in a financial context | Advice-word check (should, recommend, better…). |
| Length limits | Word count (≤ 250) and bullet count (≤ 6) enforced in code. |
| Wrong fee facts for a new period | Fee Facts guard stops the run if the fee issue isn't covered. |
| Unapproved output | Doc and email only on the approved path; email is a draft only. |

---

## Known limits

- **Themes are not stable across periods.** Each run defines its own themes, so week-to-week theme comparison isn't possible as built. A fix would be to give the theme step last period's themes as a starting list.
- **AI grouping varies a little between runs** (the brokerage group had 10 or 13 reviews in different runs; the fee chosen was the same). Counts shown in the pulse always come from code.
- **Ranking by count can hide painful themes.** In a test period, a 1.2★ cashback theme sat outside the top 3. Average rating is shown per theme, but not used for ranking.
- **2-week trends often rest on small samples**; the pulse flags samples under 100 reviews.
- **Free-tier quota.** During development, the output of the expensive theme step was reused (n8n "pinned data") from a genuine earlier run on the same 951 reviews, to stay within 20 requests a day. The live link and the final demo run the full workflow fresh.
- The keyword fee filter is only a cross-check; the AI is the main fee detector.

---

## Repository contents

```
README.md                         this file
sources.md                        source list (6 URLs)
reviews_sample.csv                60 of the 951 reviews (incl. the 10 brokerage reviews); no reviewer names or IDs
workflow/INDMoney_Review_Pulse.json   n8n workflow export (no credentials)
scripts/collect_reviews.py        Colab script to collect Play Store reviews
samples/                          weekly pulse, fee explainer, doc entry, email draft
screenshots/                      approval page, Google Doc entry, Gmail draft
```
