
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
