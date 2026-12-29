from pathlib import Path
import pandas as pd

DEFINITIONS = {
    "amfi_code": "Unique scheme code issued by AMFI",
    "scheme_name": "Name of the mutual fund scheme",
    "fund_house": "Asset management company",
    "category": "Scheme category",
    "date": "Date of the record",
    "nav": "Net asset value per unit (INR)",
    "investor_id": "Investor identifier",
    "transaction_date": "Date of the transaction",
    "transaction_type": "SIP, Lumpsum or Redemption",
    "amount_inr": "Transaction amount (INR)",
    "state": "Investor's state",
    "kyc_status": "Verified, Pending or Rejected",
    "expense_ratio_pct": "Annual fund expense (%)",
    "aum_crore": "Assets under management (INR crore)",
}

lines = ["# Data Dictionary", ""]
for path in sorted(Path("data/processed").glob("*.csv")):
    try:
        df = pd.read_csv(path)
    except pd.errors.EmptyDataError:
        print("Skipped empty file:", path.name)
        continue
    lines += [f"## {path.stem}", f"Source: data/processed/{path.name}", "",
              "| Column | Type | Business definition |", "|---|---|---|"]
    for col in df.columns:
        meaning = DEFINITIONS.get(col, "TODO: add definition")
        lines.append(f"| {col} | {df[col].dtype} | {meaning} |")
    lines.append("")

Path("data_dictionary.md").write_text("\n".join(lines), encoding="utf-8")
print("data_dictionary.md created")