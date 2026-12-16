import sqlite3, pandas as pd, requests, time, os

BUSINESSES = [
    "https://www.yelp.com/biz/red-rocks-amphitheatre-morrison-5",
    "https://www.yelp.com/biz/madison-square-garden-new-york",
    "https://www.yelp.com/biz/bridgestone-arena-nashville",
    "https://www.yelp.com/biz/the-greek-theatre-los-angeles",
    "https://www.yelp.com/biz/united-center-chicago",
    "https://www.yelp.com/biz/crypto-arena-los-angeles",
    "https://www.yelp.com/biz/american-airlines-center-dallas",
    "https://www.yelp.com/biz/hollywood-palladium-hollywood-2",
    "https://www.yelp.com/biz/barclays-center-brooklyn-2",
    "https://www.yelp.com/biz/ryman-auditorium-nashville",
    "https://www.yelp.com/biz/the-wiltern-los-angeles",
    "https://www.yelp.com/biz/the-hollywood-bowl-los-angeles-2",
    "https://www.yelp.com/biz/toyota-center-houston"
]

if os.path.exists('musvendb.db'):
    os.remove('musvendb.db')

API_URL = "https://yelp-scraper.omkar.cloud/businesses/reviews"
API_KEY = os.getenv("omkar_api_key")
con = sqlite3.connect("musvendb.db")
cur = con.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS musvenandb (
        text TEXT,
        span TEXT,
        label TEXT,
        ordinal INTEGER
    )
""")

for business in BUSINESSES:
    querystring = {
        "business": business,
        "sort_by": "newest",
        "page_size": "49"
    }

    response = requests.get(
        API_URL,
        headers={"API-Key": API_KEY},
        params=querystring,
        timeout=60
    )
    response.raise_for_status()
    reviews = response.json()["reviews"]

    for r in reviews:
        cur.execute("""
            INSERT INTO musvenandb (text, span, label, ordinal)
            VALUES (?, NULL, NULL, NULL)
        """, (r.get("text"),))

    con.commit()
    time.sleep(1)

df = pd.read_sql_query("SELECT * FROM musvenandb", con)

with pd.ExcelWriter("musvendb.xlsx", engine="openpyxl") as writer:
  df.to_excel(writer, sheet_name="musvenandb", index=False)

con.close()