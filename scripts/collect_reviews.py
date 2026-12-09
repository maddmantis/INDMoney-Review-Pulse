# Collect Google Play reviews for one app over a fixed window (run in Google Colab).
# Output: a CSV with review_id, date, rating, lang, text, words. Emails and phone numbers are removed.

!pip install -q google-play-scraper

import pandas as pd
from datetime import datetime, timedelta
from google_play_scraper import reviews, Sort
from google.colab import files

# ---- Settings ----
APP_ID    = "in.indwealth"          # INDmoney
APP_NAME  = "INDmoney"
END_DATE  = datetime(2026, 12, 6)   # last day to include
WEEKS     = 12                      # window length
MAX_PAGES = 150                     # safety limit (200 reviews per page)
# -------------------

start = END_DATE - timedelta(weeks=WEEKS) + timedelta(days=1)
end_exclusive = END_DATE + timedelta(days=1)

rows, token, pages, last_date = [], None, 0, None
while pages < MAX_PAGES:
    batch, token = reviews(APP_ID, lang="en", country="in", sort=Sort.NEWEST,
                           count=200, continuation_token=token)
    pages += 1
    if not batch:
        break
    last_date = batch[-1]["at"]
    rows += [r for r in batch if start <= r["at"] < end_exclusive]
    if pages % 10 == 0:
        print(f"  page {pages}: reached {last_date.date()}, kept {len(rows)} so far")
    if last_date < start:
        break

complete = last_date is not None and last_date < start
if not complete:
    print("WARNING: stopped before reaching the start date; the window is incomplete.")

raw = pd.DataFrame(rows).drop_duplicates("reviewId")
print(f"Reviews in window: {len(raw)}")

df = pd.DataFrame({
    "review_id": raw["reviewId"],
    "date": raw["at"].dt.date,
    "rating": raw["score"],
    "lang": "en",
    "text": raw["content"].fillna(""),
})
# Remove personal data
df["text"] = (df["text"]
              .str.replace(r"\S+@\S+\.\S+", "[removed]", regex=True)
              .str.replace(r"\+?\d[\d\s-]{8,}\d", "[removed]", regex=True))
df["words"] = df["text"].str.split().str.len()

filename = f"reviews_{APP_NAME.lower()}_{start.date()}_to_{END_DATE.date()}.csv"
df.sort_values("date", ascending=False).to_csv(filename, index=False)
print(f"Saved {len(df)} reviews to {filename}")
files.download(filename)
