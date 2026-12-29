# Data Dictionary

## 1788499982117-e3d6ab98-09_portfolio_holdings
Source: data/processed/1788499982117-e3d6ab98-09_portfolio_holdings.csv

| Column | Type | Business definition |
|---|---|---|
| amfi_code | int64 | Unique scheme code issued by AMFI |
| stock_symbol | str | TODO: add definition |
| stock_name | str | TODO: add definition |
| sector | str | TODO: add definition |
| weight_pct | float64 | TODO: add definition |
| market_value_cr | float64 | TODO: add definition |
| current_price_inr | float64 | TODO: add definition |
| portfolio_date | str | TODO: add definition |

## 1788499982615-f9647ab2-10_benchmark_indices
Source: data/processed/1788499982615-f9647ab2-10_benchmark_indices.csv

| Column | Type | Business definition |
|---|---|---|
| date | str | Date of the record |
| index_name | str | TODO: add definition |
| close_value | float64 | TODO: add definition |

## 1788499984405-d702a6c6-04_monthly_sip_inflows
Source: data/processed/1788499984405-d702a6c6-04_monthly_sip_inflows.csv

| Column | Type | Business definition |
|---|---|---|
| month | str | TODO: add definition |
| sip_inflow_crore | int64 | TODO: add definition |
| active_sip_accounts_crore | float64 | TODO: add definition |
| new_sip_accounts_lakh | float64 | TODO: add definition |
| sip_aum_lakh_crore | float64 | TODO: add definition |
| yoy_growth_pct | float64 | TODO: add definition |

## 1788499984721-4b860901-05_category_inflows
Source: data/processed/1788499984721-4b860901-05_category_inflows.csv

| Column | Type | Business definition |
|---|---|---|
| month | str | TODO: add definition |
| category | str | Scheme category |
| net_inflow_crore | float64 | TODO: add definition |

## 1788499985036-da4a0c4a-06_industry_folio_count
Source: data/processed/1788499985036-da4a0c4a-06_industry_folio_count.csv

| Column | Type | Business definition |
|---|---|---|
| month | str | TODO: add definition |
| total_folios_crore | float64 | TODO: add definition |
| equity_folios_crore | float64 | TODO: add definition |
| debt_folios_crore | float64 | TODO: add definition |
| hybrid_folios_crore | float64 | TODO: add definition |
| others_folios_crore | float64 | TODO: add definition |

## aum
Source: data/processed/aum.csv

| Column | Type | Business definition |
|---|---|---|
| date | str | Date of the record |
| fund_house | str | Asset management company |
| aum_lakh_crore | float64 | TODO: add definition |
| aum_crore | int64 | Assets under management (INR crore) |
| num_schemes | int64 | TODO: add definition |

## fund_master
Source: data/processed/fund_master.csv

| Column | Type | Business definition |
|---|---|---|
| amfi_code | int64 | Unique scheme code issued by AMFI |
| fund_house | str | Asset management company |
| scheme_name | str | Name of the mutual fund scheme |
| category | str | Scheme category |
| sub_category | str | TODO: add definition |
| plan | str | TODO: add definition |
| launch_date | str | TODO: add definition |
| benchmark | str | TODO: add definition |
| expense_ratio_pct | float64 | Annual fund expense (%) |
| exit_load_pct | float64 | TODO: add definition |
| min_sip_amount | int64 | TODO: add definition |
| min_lumpsum_amount | int64 | TODO: add definition |
| fund_manager | str | TODO: add definition |
| risk_category | str | TODO: add definition |
| sebi_category_code | str | TODO: add definition |

## investor_transactions
Source: data/processed/investor_transactions.csv

| Column | Type | Business definition |
|---|---|---|
| investor_id | str | Investor identifier |
| transaction_date | str | Date of the transaction |
| amfi_code | int64 | Unique scheme code issued by AMFI |
| transaction_type | str | SIP, Lumpsum or Redemption |
| amount_inr | int64 | Transaction amount (INR) |
| state | str | Investor's state |
| city | str | TODO: add definition |
| city_tier | str | TODO: add definition |
| age_group | str | TODO: add definition |
| gender | str | TODO: add definition |
| annual_income_lakh | float64 | TODO: add definition |
| payment_mode | str | TODO: add definition |
| kyc_status | str | Verified, Pending or Rejected |

## mfapi_nav_118632
Source: data/processed/mfapi_nav_118632.csv

| Column | Type | Business definition |
|---|---|---|
| date | str | Date of the record |
| nav | float64 | Net asset value per unit (INR) |
| scheme_code | int64 | TODO: add definition |
| short_label | str | TODO: add definition |
| api_scheme_name | str | TODO: add definition |

## mfapi_nav_119092
Source: data/processed/mfapi_nav_119092.csv

| Column | Type | Business definition |
|---|---|---|
| date | str | Date of the record |
| nav | float64 | Net asset value per unit (INR) |
| scheme_code | int64 | TODO: add definition |
| short_label | str | TODO: add definition |
| api_scheme_name | str | TODO: add definition |

## mfapi_nav_119551
Source: data/processed/mfapi_nav_119551.csv

| Column | Type | Business definition |
|---|---|---|
| date | str | Date of the record |
| nav | float64 | Net asset value per unit (INR) |
| scheme_code | int64 | TODO: add definition |
| short_label | str | TODO: add definition |
| api_scheme_name | str | TODO: add definition |

## mfapi_nav_120503
Source: data/processed/mfapi_nav_120503.csv

| Column | Type | Business definition |
|---|---|---|
| date | str | Date of the record |
| nav | float64 | Net asset value per unit (INR) |
| scheme_code | int64 | TODO: add definition |
| short_label | str | TODO: add definition |
| api_scheme_name | str | TODO: add definition |

## mfapi_nav_120841
Source: data/processed/mfapi_nav_120841.csv

| Column | Type | Business definition |
|---|---|---|
| date | str | Date of the record |
| nav | float64 | Net asset value per unit (INR) |
| scheme_code | int64 | TODO: add definition |
| short_label | str | TODO: add definition |
| api_scheme_name | str | TODO: add definition |

## mfapi_nav_125497_hdfc_top_100
Source: data/processed/mfapi_nav_125497_hdfc_top_100.csv

| Column | Type | Business definition |
|---|---|---|
| date | str | Date of the record |
| nav | float64 | Net asset value per unit (INR) |
| scheme_code | int64 | TODO: add definition |
| scheme_name | str | Name of the mutual fund scheme |

## mfapi_nav_5_key_schemes
Source: data/processed/mfapi_nav_5_key_schemes.csv

| Column | Type | Business definition |
|---|---|---|
| date | str | Date of the record |
| nav | float64 | Net asset value per unit (INR) |
| scheme_code | int64 | TODO: add definition |
| short_label | str | TODO: add definition |
| api_scheme_name | str | TODO: add definition |

## nav_history
Source: data/processed/nav_history.csv

| Column | Type | Business definition |
|---|---|---|
| date | str | Date of the record |
| amfi_code | int64 | Unique scheme code issued by AMFI |
| nav | float64 | Net asset value per unit (INR) |

## scheme_performance
Source: data/processed/scheme_performance.csv

| Column | Type | Business definition |
|---|---|---|
| amfi_code | int64 | Unique scheme code issued by AMFI |
| scheme_name | str | Name of the mutual fund scheme |
| fund_house | str | Asset management company |
| category | str | Scheme category |
| plan | str | TODO: add definition |
| return_1yr_pct | float64 | TODO: add definition |
| return_3yr_pct | float64 | TODO: add definition |
| return_5yr_pct | float64 | TODO: add definition |
| benchmark_3yr_pct | float64 | TODO: add definition |
| alpha | float64 | TODO: add definition |
| beta | float64 | TODO: add definition |
| sharpe_ratio | float64 | TODO: add definition |
| sortino_ratio | float64 | TODO: add definition |
| std_dev_ann_pct | float64 | TODO: add definition |
| max_drawdown_pct | float64 | TODO: add definition |
| aum_crore | int64 | Assets under management (INR crore) |
| expense_ratio_pct | float64 | Annual fund expense (%) |
| morningstar_rating | int64 | TODO: add definition |
| risk_grade | str | TODO: add definition |
| flag_missing_return | int64 | TODO: add definition |
| flag_return_anomaly | int64 | TODO: add definition |
| flag_expense_ratio | int64 | TODO: add definition |
