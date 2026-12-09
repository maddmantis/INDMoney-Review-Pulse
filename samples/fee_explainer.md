# Fee explainer (sample)

Test run, 9 Dec 2026 · `explainer_ok: true` (every number found in its cited source, no advice wording)

**Fee issue identified:** brokerage. Users were confused about why different users pay different F&O brokerage (₹5 vs ₹20), whether the app is brokerage-free, and what else is charged per order.

```
Fee explainer: brokerage

• Brokerage is charged per executed order. Equity delivery and intraday brokerage is 0.1% of order value or ₹20, whichever is lower, with a minimum of ₹2 per executed order. [1]
• Futures and options brokerage is ₹20 per executed order, though a ₹5 per order F&O brokerage offer applies to specific new clients onboarded between 1 Aug 2025 and 31 Dec 2025. [1, 2]
• When promotional offers no longer apply, standard brokerage under the applicable tariff sheet applies automatically to subsequent transactions. [2]
• Statutory and regulatory charges are listed separately from brokerage, including securities transaction tax, exchange transaction charges, SEBI charges, IPFT charges, stamp duty on the buy side, and GST. [1]
• GST is 18% on brokerage, DP charges, exchange transaction charges, SEBI charges, and auto square-off charges. [1]
• Additional charges include a DP charge of ₹18.5 plus GST per ISIN per day when selling shares from demat, auto square-off at ₹50 per position, and call & trade at ₹500 per order. [1]

Sources:
[1] INDmoney: Indian Stocks pricing: https://www.indmoney.com/pricing?type=indian-stocks
[2] INDstocks: ₹5 per order F&O brokerage offer, terms and conditions: https://www.indmoney.com/page/fno-brokerage-tnc

Last checked: 9 Dec 2026
```

Questions users asked that the official pages do not answer (order-modification fees, minimum brokerage on US stocks) were deliberately left out. Since this run, the prompt also tells the model to state offer dates without saying whether an offer is still active.
