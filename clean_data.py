"""Clean every CSV in data/raw and save the results to data/processed."""
from pathlib import Path
import pandas as pd

# Find the project folder (the one with requirements.txt), even from notebooks/
here = Path.cwd()
ROOT = next((p for p in [here, *here.parents] if (p / "requirements.txt").exists()), here)
RAW, OUT, REJ = ROOT / "data/raw", ROOT / "data/processed", ROOT / "data/rejected"
OUT.mkdir(parents=True, exist_ok=True)
REJ.mkdir(parents=True, exist_ok=True)

# Other column spellings -> the names used in this code
ALIASES = {"scheme_code": "amfi_code", "nav_date": "date", "amount": "amount_inr",
           "expense_ratio": "expense_ratio_pct", "aum": "aum_crore"}

def parse_dates(s):
    s = s.astype("string").str.strip()
    iso = pd.to_datetime(s, format="%Y-%m-%d", errors="coerce")
    other = pd.to_datetime(s.where(iso.isna()), format="mixed", dayfirst=True, errors="coerce")
    return iso.fillna(other)

def to_number(s):
    return pd.to_numeric(s.astype("string").str.replace(r"[%,]", "", regex=True), errors="coerce")

def reject(df, bad, filename):
    if bad.any():
        df[bad].to_csv(REJ / filename, index=False)
        print(f"  {bad.sum()} bad rows saved to data/rejected/{filename}")
    return df[~bad].copy()

def clean_nav(df):
    df["date"] = parse_dates(df["date"])
    df["nav"] = to_number(df["nav"])
    df = reject(df, df["date"].isna() | df["amfi_code"].isna(), "nav_bad.csv")
    df.loc[~(df["nav"] > 0).fillna(False), "nav"] = None
    df = df.sort_values(["amfi_code", "date"]).drop_duplicates(["amfi_code", "date"], keep="last")
    parts = []
    for code, g in df.groupby("amfi_code"):
        g = g.set_index("date").asfreq("D")   # add weekends and holidays
        g["amfi_code"] = code
        parts.append(g.ffill().reset_index())
    return pd.concat(parts, ignore_index=True).dropna(subset=["nav"])

def clean_transactions(df):
    df = df.drop_duplicates().copy()
    key = df["transaction_type"].astype("string").str.lower().str.replace(r"[^a-z]", "", regex=True)
    df["transaction_type"] = key.map({"sip": "SIP", "lumpsum": "Lumpsum",
                                      "redemption": "Redemption", "redeem": "Redemption"})
    df["transaction_date"] = parse_dates(df["transaction_date"])
    df["amount_inr"] = to_number(df["amount_inr"])
    df["kyc_status"] = df["kyc_status"].astype("string").str.strip().str.title()
    bad = (df["transaction_type"].isna() | df["transaction_date"].isna()
           | ~(df["amount_inr"] > 0).fillna(False)
           | ~df["kyc_status"].isin(["Verified", "Pending", "Rejected"]))
    return reject(df, bad, "transactions_bad.csv")

def clean_performance(df):
    df = df.drop_duplicates().copy()
    returns = [c for c in df.columns if "return" in c]
    for c in returns:
        df[c] = to_number(df[c])
    df["flag_missing_return"] = df[returns].isna().any(axis=1).astype(int)
    df["flag_return_anomaly"] = ((df[returns] < -60) | (df[returns] > 100)).any(axis=1).astype(int)
    df["expense_ratio_pct"] = to_number(df["expense_ratio_pct"])
    df["flag_expense_ratio"] = (~df["expense_ratio_pct"].between(0.1, 2.5)).astype(int)
    if "aum_crore" in df.columns:
        df["aum_crore"] = to_number(df["aum_crore"])
    return df

def clean_other(df):
    for c in df.columns:
        if c == "date" or c.endswith("_date"):
            df[c] = parse_dates(df[c])
    return df.drop_duplicates()

# file name contains -> (output name, function, columns it needs)
RULES = {
    "nav_history": ("nav_history", clean_nav, ["amfi_code", "date", "nav"]),
    "investor_transaction": ("investor_transactions", clean_transactions,
                             ["transaction_type", "transaction_date", "amount_inr", "kyc_status"]),
    "scheme_performance": ("scheme_performance", clean_performance, ["expense_ratio_pct"]),
    "fund_master": ("fund_master", clean_other, []),
    "aum": ("aum", clean_other, []),
}

files = sorted(RAW.glob("*.csv"))
print(f"Reading from {RAW}\nFound {len(files)} CSV files")
problems = []
for path in files:
    print(f"\n{path.name}")
    try:
        df = pd.read_csv(path)
    except pd.errors.EmptyDataError:
        df = pd.DataFrame()
    if df.empty:
        problems.append(f"{path.name}: file is empty, get it again")
        print("  SKIPPED: empty file")
        continue
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    print("  columns:", list(df.columns))
    name, func, needed = next((rule for key, rule in RULES.items() if key in path.stem.lower()),
                              (path.stem, clean_other, []))
    if needed:
        df = df.rename(columns={a: b for a, b in ALIASES.items() if b not in df.columns})
    missing = [c for c in needed if c not in df.columns]
    if missing:
        problems.append(f"{path.name}: missing columns {missing}")
        print("  SKIPPED: missing", missing)
        continue
    result = func(df)
    result.to_csv(OUT / f"{name}.csv", index=False, date_format="%Y-%m-%d")
    print(f"  saved {name}.csv ({len(df)} -> {len(result)} rows)")

print("\nProblems to fix:" if problems else "\nAll files cleaned.")
for p in problems:
    print(" -", p)

