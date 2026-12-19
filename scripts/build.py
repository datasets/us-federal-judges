"""Build every US federal judge appointed since 1789 from the Federal Judicial Center's Biographical Directory of
Article III Federal Judges, https://www.fjc.gov/sites/default/files/history/judges.csv

The source has one row per judge with up to six repeated groups of appointment columns, "(1)" to "(6)".
Writes data/judges.csv (one row per judge) and data/appointments.csv (one row per appointment).
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://www.fjc.gov/sites/default/files/history/judges.csv"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
APPT = {  # output column: source column (without the " (n)" suffix)
    "court_type": "Court Type", "court": "Court Name", "title": "Appointment Title",
    "appointing_president": "Appointing President", "president_party": "Party of Appointing President",
    "reappointing_president": "Reappointing President", "aba_rating": "ABA Rating", "seat_id": "Seat ID",
    "recess_appointment_date": "Recess Appointment Date", "nomination_date": "Nomination Date",
    "hearing_date": "Hearing Date", "senate_vote_type": "Senate Vote Type", "ayes_nays": "Ayes/Nays",
    "confirmation_date": "Confirmation Date", "commission_date": "Commission Date",
    "senior_status_date": "Senior Status Date", "termination": "Termination", "termination_date": "Termination Date",
}


def clean(v):
    return " ".join((v or "").split())


def year(v):
    """FJC years are four digits, a few written "ca. 1793"; returns (year, circa)."""
    v = clean(v)
    m = re.fullmatch(r"(ca\. )?(\d{4})", v)
    assert m or not v, v
    return (m.group(2), "yes" if m.group(1) else "") if m else ("", "")


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    rows = list(csv.DictReader(io.StringIO(urllib.request.urlopen(req, timeout=120).read().decode("utf-8-sig"))))
    for c in APPT.values():
        assert f"{c} (1)" in rows[0] and f"{c} (6)" in rows[0], c
    assert len(rows) > 4000, len(rows)
    judges, appts = [], []
    for r in rows:
        name = " ".join(p for p in (clean(r["First Name"]), clean(r["Middle Name"]), clean(r["Last Name"]), clean(r["Suffix"])) if p)
        n = 0
        for i in range(1, 7):
            if not clean(r[f"Court Name ({i})"]):
                continue
            n += 1
            appts.append([r["jid"], name, n, *(clean(r[f"{c} ({i})"]) for c in APPT.values()), clean(r["Gender"]), clean(r["Race or Ethnicity"])])
        first = min((a[3 + list(APPT).index("commission_date")] for a in appts[len(appts) - n:] if a[3 + list(APPT).index("commission_date")]), default="")
        judges.append([r["jid"], name, *year(r["Birth Year"]), *year(r["Death Year"]), clean(r["Gender"]),
                       clean(r["Race or Ethnicity"]), clean(r["Birth State"]), n, first])
    assert len({j[0] for j in judges}) == len(judges)
    judges.sort(key=lambda j: (j[-1] or "9999", j[1]))
    appts.sort(key=lambda a: (a[3 + list(APPT).index("commission_date")] or "9999", a[1]))
    with open(ROOT / "data" / "judges.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["judge_id", "name", "birth_year", "birth_year_circa", "death_year", "death_year_circa", "gender", "race_or_ethnicity", "birth_state", "appointments", "first_commission_date"])
        w.writerows(judges)
    with open(ROOT / "data" / "appointments.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["judge_id", "name", "sequence", *APPT, "gender", "race_or_ethnicity"])
        w.writerows(appts)
    print(f"{len(judges)} judges, {len(appts)} appointments, latest commission {max(a[3 + list(APPT).index('commission_date')] for a in appts)}")


if __name__ == "__main__":
    main()
