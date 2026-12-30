# MediFlow

**Emergency Department Intelligence** | Python · Pandas · PostgreSQL · SQL · Streamlit · Plotly

## Live Demo

The live MediFlow app is available here: https://mediflow-8uq4hc8yw5htvqr9oyw5jd.streamlit.app/

Live demo: Deployment pending; link will be added after verification.

---

## Project Overview

MediFlow is a portfolio project that transforms raw Emergency Department (ED) data into actionable insights through a multi-section Streamlit dashboard. Built with Python, Pandas, PostgreSQL, and SQL analytics, it provides healthcare administrators and data analysts with a clear view of patient flow, clinical outcomes, data quality, and vital-sign patterns.

> **⚠️ Disclaimer:** This project is for educational and portfolio purposes only. It is **not** intended for clinical use.

---

## Dashboard Sections

| # | Section | Description |
|---|---------|-------------|
| 1 | **Executive Overview** | High-level KPIs: encounter volume, unique patients, admission rate, and average length of stay. |
| 2 | **Patient Flow** | Disposition breakdown, admission trends, and throughput analysis. |
| 3 | **Acuity & Outcomes** | Acuity-level distribution, length-of-stay analysis, and outcome metrics. |
| 4 | **Data Quality** | Coverage checks, missing-value profiles, and completeness scoring across key clinical fields. |
| 5 | **Vital-Sign Review** | Exploratory vital-threshold screening with coverage tracking. |

---

## Validated Sample Findings

All figures below are from the synthetic demo dataset shipped with this project.

| Metric | Value |
|--------|-------|
| Total encounters | 222 |
| Unique patients | 64 |
| ADMITTED disposition count | 150 |
| Disposition-based admission rate | 67.57 % |
| Average length of stay | 8.10 h |
| Median length of stay | 5.84 h |
| Stays >= 8 hours | 63 |
| Stays >= 24 hours | 6 |
| Vital-sign coverage | 92.79 % |
| Diagnosis coverage | 99.55 % |

### Important Note on `hadm_id`

The `hadm_id` column is non-null for **172** encounters. This figure must **not** be confused with the **ADMITTED disposition count of 150**. The two metrics measure different things and serve different analytical purposes.

### Timestamp Limitations

Timestamps in the demo dataset are **synthetically shifted**. Because of this, **no real calendar or weekday trend claims** should be made from the data. Any observed day-of-week or time-of-day patterns are artefacts of the shifting process, not genuine operational signals.

### Privacy

**No patient-level data is published.** All data in this repository is synthetic and contains no real patient information.

### Vital Threshold Screen

The vital-threshold screen is **exploratory only**. It has **not** been clinically validated and should not be used to make clinical decisions.

---

## Getting Started

### Prerequisites

- Python 3.9+
- PostgreSQL 14+

### Installation

```bash
pip install -r requirements.txt
```

### Run the Dashboard

```bash
streamlit run app.py
```

---

## Project Structure

```
MediFlow/
├── app.py                          # Streamlit application entry point
├── data/
│   └── demo_aggregates/
│       └── dashboard.json          # Aggregated demo data for the dashboard
├── scripts/                        # Data preparation and utility scripts
├── sql/                            # SQL queries and schema definitions
└── tests/                          # Unit and integration tests
```

---

## Disclaimer

MediFlow is a **portfolio project** created for demonstration purposes. It is **not** designed, tested, or approved for clinical use. All data is synthetic. No real patient information is contained in this repository.

---

## Tech Stack

- **Python** — Core language
- **Pandas** — Data manipulation and analysis
- **PostgreSQL** — Database and SQL analytics
- **SQL** — Query-based data transformations
- **Streamlit** — Interactive web dashboard
- **Plotly** — Interactive charts and visualizations
