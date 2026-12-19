Women were 1% of new federal judges in the 1960s and about half in the 2020s. Joe Biden appointed women to 64% of his 235 judgeships; Ronald Reagan, who appointed more judges than any other president (387), chose women for 8%. This dataset lists every judge in the Federal Judicial Center's directory of Article III judges since 1789: 4,098 judges and 4,800 appointments to the Supreme Court, the courts of appeals, the district courts, the Court of International Trade and historical courts (the old circuit courts, the Court of Claims, the Customs Court and the Court of Customs and Patent Appeals), with the appointing president, Senate votes, dates and how each judge's service ended, from the Federal Judicial Center.

## What stands out

- **The share of women has mostly risen under Democratic presidents and fallen back under Republicans**: 16% for Carter, 8% for Reagan, 19% for George H.W. Bush, 30% for Clinton, 22% for George W. Bush, 42% for Obama, 23% for Trump and 64% for Biden.
- **Reagan and Clinton appointed the most judges**, 387 and 383. Donald Trump has 303 commissioned judges across his two terms, 66 of them since January 2025, and 14 more nominees listed without a commission date.
- **The first woman in the directory** is Genevieve Cline, commissioned to the US Customs Court in 1928 (Congress made it an Article III court in 1956); Florence Allen, appointed to the Sixth Circuit in 1934, was the first woman on a court that was Article III at the time.

## Data

- `data/judges.csv`: one row per judge: name, birth and death years (a few approximate, flagged), gender, race or ethnicity, state of birth, number of appointments and date of first commission.
- `data/appointments.csv`: one row per appointment (a judge promoted from a district court to a court of appeals has two): court, title, appointing president and party, ABA rating, nomination, hearing, confirmation and commission dates, Senate vote, senior status date, how and when service on that court ended, and the judge's gender and race or ethnicity.

Counts here are of appointments, so a judge appointed twice by the same president counts twice; they include 29 recess appointments the Senate never confirmed and recent nominees not yet commissioned. Article III judges are those appointed for life under the Constitution's Article III; bankruptcy and magistrate judges, and judges of territorial and specialised courts outside Article III, are not included. Gender and race or ethnicity are as the Federal Judicial Center records them; for a few recent judges they are "Not Yet Available". Biographical detail (education, career) is in the FJC directory.

## Source and licence

Federal Judicial Center, [Biographical Directory of Article III Federal Judges, 1789-present](https://www.fjc.gov/history/judges) ([CSV export](https://www.fjc.gov/sites/default/files/history/judges.csv)). The FJC is an agency of the federal judiciary; no licence is stated, and as a work of the US federal government the data are in the public domain in the US, and so is this package. Please credit the Federal Judicial Center.

## Upkeep

Updated weekly. The FJC adds judges as they are commissioned; a GitHub Actions job checks weekly, rebuilds both files with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The figures quoted above are for appointments to 11 December 2026.
