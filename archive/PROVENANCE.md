# Provenance

`daily.csv.gz` (sha256 2104cb3b79443d17eb4e5c327c13321dd44446c3a5ddd6ea445affe480653c96): nine series of the Bundesbank's "Term structure of interest rates on listed Federal securities (method by Svensson)", daily, `BBSIS.D.I.ZST.ZI.EUR.S1311.B.A604.R<years>XX.R.A.A._Z._Z.A`, from https://api.statistiken.bundesbank.de/rest/data/BBSIS/ . `monthly.csv.gz` has the same series by month (`BBSIS.M....`). Values as published; days without a value (weekends and holidays) left out. Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. They are snapshots; the scheduled job updates `data/` only.

Licence: the Bundesbank's terms (https://www.bundesbank.de/en/homepage/user-information/terms-of-use-642972?index=2) say "You are free to save, forward or reproduce the information produced in physical or electronic form by the Deutsche Bundesbank for your personal or professional use", unaltered and citing "Source: Deutsche Bundesbank". For central bank statistics a second page (index=6) adds that they "may be reused free of charge on the condition that the source is quoted" and that they are not modified, "irrespective of any subsequent commercial or non-commercial use".

Changes made: nine of the published maturities chosen and put in columns, months dated by their first day. No figure altered.
