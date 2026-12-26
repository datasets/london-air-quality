#!/usr/bin/env python3
"""Rebuild both tables from the two CSV files on the London Datastore. Standard library only."""
import csv
import datetime
import io
import os
import urllib.request

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
BASE = "https://data.london.gov.uk/download/ep8rw/"
FILES = {
    "monthly-averages.csv": BASE + "1d9847eb-56ac-4168-9e74-93609fcee134/air-quality-london-monthly-averages.csv",
    "time-of-day-per-month.csv": BASE + "576175f3-b515-4c77-a6a2-6e222a3e5340/air-quality-london-time-of-day.csv",
}
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"


def month(text):
    return datetime.datetime.strptime(text, "%b-%y").strftime("%Y-%m-01")


def mend_labels(rows):
    """Correct two month labels in the monthly file; the hourly file has both months labelled properly.

    A second Dec-12 row sits between Nov-13 and Jan-14, and the last row, published on 8 August 2019, is
    labelled Aug-19 but equals the mean of July's 24 hourly rows.
    """
    for i, r in enumerate(rows):
        if r[0] == "Dec-12" and rows[i - 1][0] == "Nov-13":
            r[0] = "Dec-13"
        if r[0] == "Aug-19" and rows[i - 1][0] == "Jun-19":
            r[0] = "Jul-19"


for name, url in FILES.items():
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    rows = list(csv.reader(io.StringIO(urllib.request.urlopen(req, timeout=60).read().decode("utf-8-sig"))))
    with open(os.path.join(DATA, name), newline="", encoding="utf-8-sig") as f:
        header = next(csv.reader(f))
    same = lambda cols: [c.replace(":", " ").split(" (")[0] for c in cols if c.startswith("London")]
    assert same(rows[0]) == same(header), name
    body = rows[1:]
    if name.startswith("monthly"):
        mend_labels(body)
    out = [[month(r[0])] + ["" if v.strip() in ("", ".") else v for v in r[1:]] for r in body]
    months = sorted({r[0] for r in out})
    span = [f"{y}-{m:02d}-01" for y in range(2008, 2100) for m in range(1, 13)][:len(months)]
    assert months == span and len(out) == len(months) * (1 if name.startswith("monthly") else 24), name
    with open(os.path.join(DATA, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(out)
    print(name, len(out), out[0][0], out[-1][0])
