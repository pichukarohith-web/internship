from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent / "data" / "processed"

def recommend(risk):
    nav = pd.read_csv(DATA / "nav_history.csv", parse_dates=["date"])
    funds = pd.read_csv(DATA / "fund_master.csv")
    funds = funds.rename(columns={"risk_category": "risk_grade"})

    nav = nav.sort_values(["amfi_code", "date"]).drop_duplicates(["amfi_code", "date"])
    nav["return"] = nav.groupby("amfi_code")["nav"].pct_change()
    stats = nav.groupby("amfi_code")["return"].agg(["mean", "std"])
    funds["sharpe"] = funds["amfi_code"].map(stats["mean"] / stats["std"] * 252 ** 0.5)

    match = funds[funds["risk_grade"].str.strip().str.lower() == risk.strip().lower()]
    return match.nlargest(3, "sharpe")[["scheme_name", "risk_grade", "sharpe"]]

if __name__ == "__main__":
    result = recommend(input("Risk appetite (Low / Moderate / High): "))
    print(result.to_string(index=False) if len(result) else "No matching funds.")
