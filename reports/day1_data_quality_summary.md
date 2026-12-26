# Day 1 Data Quality Summary

- **Datasets Loaded:** 10 CSV files in `data/raw/` plus live `mfapi.in` NAV extracts (`125497` and 5 key bluechip schemes).
- **AMFI Code Validation (`fund_master` vs. `nav_history`):**
  - Unique codes in `fund_master`: `<count>`
  - Unique codes in `nav_history`: `<count>`
  - Missing in `nav_history`: `<count>` (`<list or note if 0>`)
  - Extra in `nav_history`: `<count>`
- **Key Anomalies Observed:**
  - *Type / formatting issues:* `<e.g., date strings, comma-formatted numbers, int vs. str scheme_code>`
  - *Missing / duplicate records:* `<e.g., nulls in risk_grade or duplicate dates>`
- **Next Action:** Standardize data types, deduplicate keys, and write cleaned outputs to `data/processed/`.