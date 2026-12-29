"""Load the cleaned data into bluestock_mf.db. Skips anything missing or empty."""
from pathlib import Path
import re
import sqlite3
import pandas as pd

here = Path.cwd()
ROOT = next((p for p in [here, *here.parents] if (p / "requirements.txt").exists()), here)
RAW, OUT, DB = ROOT / "data/raw", ROOT / "data/processed", ROOT / "bluestock_mf.db"

def read(path):
    """Return the CSV, or an empty table if it is missing or blank."""
    try:
        df = pd.read_csv(path)
    except (FileNotFoundError, pd.errors.EmptyDataError):
        return pd.DataFrame()
    df.columns = df.columns.str.strip().str.lower()
    return df

def nav_from_mfapi():
    """Build NAV history from the mfapi_nav_<code>.csv files."""
    parts = []
    for path in sorted(RAW.glob("mfapi_nav_*.csv")):
        df = read(path)
        if not {"date", "nav"} <= set(df.columns):
            print(f"  {path.name}: skipped (empty, or no date/nav columns)")
            continue
        code = int(re.search(r"\d+", path.stem).group())
        d = pd.DataFrame({
            "date": pd.to_datetime(df["date"], format="mixed", dayfirst=not str(df["date"].iloc[0])[:4].isdigit(), errors="coerce"),
            "nav": pd.to_numeric(df["nav"], errors="coerce")})
        d = d[d["date"].notna() & (d["nav"] > 0)].drop_duplicates("date").sort_values("date")
        if d.empty:
            continue
        d = d.set_index("date").asfreq("D").ffill().reset_index()
        d["amfi_code"] = code
        parts.append(d)
    return pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()

nav = read(OUT / "nav_history.csv")
if nav.empty:
    print("nav_history is empty: building it from the mfapi files")
    nav = nav_from_mfapi()
    if not nav.empty:
        OUT.mkdir(parents=True, exist_ok=True)
        nav.to_csv(OUT / "nav_history.csv", index=False, date_format="%Y-%m-%d")

facts = {
    "fact_nav": nav.rename(columns={"date": "date_key"}),
    "fact_transactions": read(OUT / "investor_transactions.csv").rename(columns={"transaction_date": "date_key"}),
    "fact_performance": read(OUT / "scheme_performance.csv"),
    "fact_aum": read(OUT / "aum.csv").rename(columns={"date": "date_key"}),
}
for name in ["fact_nav", "fact_transactions", "fact_aum"]:
    if "date_key" in facts[name]:
        facts[name]["date_key"] = pd.to_datetime(facts[name]["date_key"], format="mixed").dt.strftime("%Y-%m-%d")

# dim_fund: every fund code found, with names from fund_master if available
codes = [df["amfi_code"] for df in facts.values() if "amfi_code" in df]
if not codes:
    raise ValueError("No usable data. Check the files in data/raw.")
fund = pd.DataFrame({"amfi_code": pd.concat(codes).dropna().astype(int).unique()})
master = read(OUT / "fund_master.csv")
if "amfi_code" in master:
    fund = fund.merge(master.drop_duplicates("amfi_code"), on="amfi_code", how="left")
if "scheme_name" not in fund:
    fund["scheme_name"] = None
fund["scheme_name"] = fund["scheme_name"].fillna("Scheme " + fund["amfi_code"].astype(str))

keys = [df["date_key"] for df in facts.values() if "date_key" in df]
dates = pd.to_datetime(pd.Series(pd.concat(keys).dropna().unique() if keys else [], dtype="object"))
dim_date = pd.DataFrame({"date_key": dates.dt.strftime("%Y-%m-%d"), "year": dates.dt.year,
                         "quarter": dates.dt.quarter, "month": dates.dt.month,
                         "day_name": dates.dt.day_name()})

SCHEMA = """
-- Step 4: star schema. Dimensions describe; facts hold the numbers.
DROP TABLE IF EXISTS fact_nav;
DROP TABLE IF EXISTS fact_transactions;
DROP TABLE IF EXISTS fact_performance;
DROP TABLE IF EXISTS fact_aum;
DROP TABLE IF EXISTS dim_fund;
DROP TABLE IF EXISTS dim_date;

CREATE TABLE dim_fund (
    amfi_code   INTEGER PRIMARY KEY,
    scheme_name TEXT NOT NULL,
    fund_house  TEXT,
    category    TEXT
);
CREATE TABLE dim_date (
    date_key TEXT PRIMARY KEY,          -- YYYY-MM-DD
    year     INTEGER NOT NULL,
    quarter  INTEGER NOT NULL,
    month    INTEGER NOT NULL,
    day_name TEXT NOT NULL
);
CREATE TABLE fact_nav (
    amfi_code INTEGER NOT NULL REFERENCES dim_fund(amfi_code),
    date_key  TEXT    NOT NULL REFERENCES dim_date(date_key),
    nav       REAL    NOT NULL CHECK (nav > 0),
    PRIMARY KEY (amfi_code, date_key)
);
CREATE TABLE fact_transactions (
    transaction_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    investor_id      TEXT,
    amfi_code        INTEGER NOT NULL REFERENCES dim_fund(amfi_code),
    date_key         TEXT    NOT NULL REFERENCES dim_date(date_key),
    transaction_type TEXT    NOT NULL CHECK (transaction_type IN ('SIP','Lumpsum','Redemption')),
    amount_inr       REAL    NOT NULL CHECK (amount_inr > 0),
    state            TEXT,
    kyc_status       TEXT    CHECK (kyc_status IN ('Verified','Pending','Rejected'))
);
CREATE TABLE fact_performance (
    amfi_code           INTEGER PRIMARY KEY REFERENCES dim_fund(amfi_code),
    return_1yr_pct      REAL,
    return_3yr_pct      REAL,
    return_5yr_pct      REAL,
    expense_ratio_pct   REAL,
    aum_crore           REAL,
    flag_missing_return INTEGER,
    flag_return_anomaly INTEGER,
    flag_expense_ratio  INTEGER
);
CREATE TABLE fact_aum (                 -- AUM is reported per fund house
    date_key   TEXT NOT NULL REFERENCES dim_date(date_key),
    fund_house TEXT NOT NULL,
    aum_crore  REAL NOT NULL,
    PRIMARY KEY (date_key, fund_house)
);
"""

# Write schema.sql ourselves; keep a copy of a different old one
schema = ROOT / "schema.sql"
if schema.exists():
    old = schema.read_bytes()
    if old.strip() and old.decode("utf-8", "replace").split() != SCHEMA.split():
        (ROOT / "schema_old.sql").write_bytes(old)
schema.write_text(SCHEMA, encoding="utf-8")

con = sqlite3.connect(DB)
try:
    con.executescript(SCHEMA)
    con.execute("PRAGMA foreign_keys = ON")
    for name, df in {"dim_fund": fund, "dim_date": dim_date, **facts}.items():
        cols = [r[1] for r in con.execute(f"PRAGMA table_info({name})")]
        use = [c for c in cols if c in df.columns]
        if df.empty or not use:
            print(f"{name:20} SKIPPED (no data)")
            continue
        df[use].to_sql(name, con, if_exists="append", index=False)
        n = con.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0]
        print(f"{name:20} csv={len(df):>7} db={n:>7} {'OK' if n == len(df) else 'MISMATCH'}")
    con.commit()
finally:
    con.close()
print("Database:", DB)
