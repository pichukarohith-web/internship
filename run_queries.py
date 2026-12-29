"""Run every query in queries.sql and print the first 5 rows."""
from pathlib import Path
import sqlite3
import pandas as pd

# Find the project folder (works in Terminal and notebook)
here = Path.cwd()
folder = next((p for p in [here, *here.parents] if (p / "requirements.txt").exists()), here)
sql_file, db_file = folder / "queries.sql", folder / "bluestock_mf.db"

if not db_file.exists():
    print("bluestock_mf.db not found. Run: python load_db.py")
elif not sql_file.exists() or not sql_file.read_text(encoding="utf-8-sig").strip():
    print("queries.sql is missing or empty. Paste the queries into it and save.")
else:
    queries = [q.strip() for q in sql_file.read_text(encoding="utf-8-sig").split(";") if q.strip()]
    print("Queries found:", len(queries))
    con = sqlite3.connect(db_file)
    for q in queries:
        print("\n" + q.splitlines()[0])
        try:
            result = pd.read_sql(q, con)
            print(result.head().to_string(index=False) if not result.empty else "  (no rows)")
        except Exception as error:
            print("  ERROR:", error)
    con.close()
