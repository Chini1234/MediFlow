"""
MediFlow – Streamlit Dashboard
A demo clinical-operations dashboard built entirely from pre-aggregated
JSON data.  No patient-level data is stored or displayed.
"""

import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# ── page config ────────────────────────────────────────────────────────
st.set_page_config(
    page_title="MediFlow Dashboard",
    page_icon="🏥",
    layout="wide",
)

# ── data path (relative to this file) ─────────────────────────────────
DATA_PATH = Path(__file__).parent / "data" / "demo_aggregates" / "dashboard.json"


@st.cache_data
def load_data():
    """Load the aggregated dashboard JSON."""
    with open(DATA_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


# ── warnings ───────────────────────────────────────────────────────────
WARNING_TIMESTAMPS = (
    "Source timestamps are shifted / deidentified and must not be "
    "interpreted as real event times."
)
WARNING_ACUITY = (
    "Acuity codes shown here require confirmation against the "
    "source coding system before clinical use."
)
WARNING_VITALS = (
    "Vital-sign thresholds used in this dashboard are exploratory "
    "only and have **not** been clinically validated."
)
WARNING_NO_PII = (
    "No patient-level data is present in this dashboard. "
    "All figures are pre-aggregated."
)


# ── sidebar navigation ─────────────────────────────────────────────────
st.sidebar.title("MediFlow Dashboard")
SECTION = st.sidebar.radio(
    "Navigate",
    [
        "Executive overview",
        "Patient flow",
        "Acuity & outcomes",
        "Data quality",
        "Vital-sign review",
    ],
)

st.sidebar.markdown("---")
st.sidebar.warning(WARNING_NO_PII)

# ── load data ──────────────────────────────────────────────────────────
data = load_data()

metadata = data.get("metadata", {})
kpis_raw = data.get("kpis", {})
hourly_raw = data.get("hourly_arrivals", [])
dispositions_raw = data.get("dispositions", [])
acuity_raw = data.get("acuity", {})
los_bands_raw = data.get("los_bands", [])
missingness_raw = data.get("missingness", [])
top_diagnoses_raw = data.get("top_diagnoses", [])
screening_raw = data.get("screening", [])
screening_by_outcome_raw = data.get("screening_by_outcome", [])


# ═══════════════════════════════════════════════════════════════════════
#  SECTION 1 – Executive overview
# ═══════════════════════════════════════════════════════════════════════
if SECTION == "Executive overview":
    st.header("Executive Overview")
    st.warning(WARNING_TIMESTAMPS)

    # metadata card
    if metadata:
        with st.expander("Dataset metadata"):
            st.json(metadata)

    # KPI metrics
    st.subheader("Key Performance Indicators")
    kpi_cols = st.columns(min(len(kpis_raw), 4) if kpis_raw else 1)
    for idx, (label, value) in enumerate(kpis_raw.items()):
        col = kpi_cols[idx % len(kpi_cols)]
        col.metric(label=label.replace("_", " ").title(), value=value)

    # Dispositions pie chart
    st.subheader("Patient Dispositions")
    if dispositions_raw:
        df_disp = pd.DataFrame(dispositions_raw)
        fig_disp = px.pie(
            df_disp,
            names=df_disp.columns[0],
            values=df_disp.columns[1],
            title="Disposition Distribution",
        )
        st.plotly_chart(fig_disp, use_container_width=True)
    else:
        st.info("No disposition data available.")


# ═══════════════════════════════════════════════════════════════════════
#  SECTION 2 – Patient flow
# ═══════════════════════════════════════════════════════════════════════
elif SECTION == "Patient flow":
    st.header("Patient Flow")
    st.warning(WARNING_TIMESTAMPS)

    # Hourly arrivals chart
    st.subheader("Hourly Arrivals")
    if hourly_raw:
        df_hourly = pd.DataFrame(hourly_raw)
        fig_hourly = px.bar(
            df_hourly,
            x=df_hourly.columns[0],
            y=df_hourly.columns[1],
            title="Arrivals by Hour",
            labels={df_hourly.columns[0]: "Hour", df_hourly.columns[1]: "Count"},
        )
        fig_hourly.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig_hourly, use_container_width=True)
    else:
        st.info("No hourly arrival data available.")

    # LOS-band chart
    st.subheader("Length-of-Stay Bands")
    if los_bands_raw:
        df_los = pd.DataFrame(los_bands_raw)
        fig_los = px.bar(
            df_los,
            x=df_los.columns[0],
            y=df_los.columns[1],
            title="Length-of-Stay Distribution",
            labels={df_los.columns[0]: "LOS Band", df_los.columns[1]: "Patients"},
        )
        st.plotly_chart(fig_los, use_container_width=True)
    else:
        st.info("No LOS-band data available.")


# ═══════════════════════════════════════════════════════════════════════
#  SECTION 3 – Acuity & outcomes
# ═══════════════════════════════════════════════════════════════════════
elif SECTION == "Acuity & outcomes":
    st.header("Acuity & Outcomes")
    st.warning(WARNING_ACUITY)

    # Acuity charts
    st.subheader("Acuity Distribution")
    if isinstance(acuity_raw, dict):
        # If acuity is a dict of lists (e.g. {"label": [...], "count": [...]})
        df_acuity = pd.DataFrame(acuity_raw)
    elif isinstance(acuity_raw, list):
        df_acuity = pd.DataFrame(acuity_raw)
    else:
        df_acuity = pd.DataFrame()

    if not df_acuity.empty:
        fig_acuity_pie = px.pie(
            df_acuity,
            names=df_acuity.columns[0],
            values=df_acuity.columns[1],
            title="Acuity Level Distribution",
        )
        st.plotly_chart(fig_acuity_pie, use_container_width=True)

        fig_acuity_bar = px.bar(
            df_acuity,
            x=df_acuity.columns[0],
            y=df_acuity.columns[1],
            title="Acuity Counts",
            labels={df_acuity.columns[0]: "Acuity Level", df_acuity.columns[1]: "Count"},
        )
        st.plotly_chart(fig_acuity_bar, use_container_width=True)

        st.subheader("Acuity Detail Table")
        st.dataframe(df_acuity, use_container_width=True)
    else:
        st.info("No acuity data available.")

    # Top diagnoses table
    st.subheader("Top Diagnoses")
    if top_diagnoses_raw:
        df_diag = pd.DataFrame(top_diagnoses_raw)
        st.dataframe(df_diag, use_container_width=True)
    else:
        st.info("No diagnosis data available.")


# ═══════════════════════════════════════════════════════════════════════
#  SECTION 4 – Data quality
# ═══════════════════════════════════════════════════════════════════════
elif SECTION == "Data quality":
    st.header("Data Quality")

    # Missingness chart
    st.subheader("Missingness Overview")
    if missingness_raw:
        df_miss = pd.DataFrame(missingness_raw)
        fig_miss = px.bar(
            df_miss,
            x=df_miss.columns[0],
            y=df_miss.columns[1],
            title="Missing Values by Field",
            labels={df_miss.columns[0]: "Field", df_miss.columns[1]: "Missing %"},
        )
        fig_miss.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig_miss, use_container_width=True)

        st.subheader("Missingness Detail Table")
        st.dataframe(df_miss, use_container_width=True)
    else:
        st.info("No missingness data available.")

    # Screening pie chart
    st.subheader("Screening Results")
    if screening_raw:
        df_screen = pd.DataFrame(screening_raw)
        fig_screen = px.pie(
            df_screen,
            names=df_screen.columns[0],
            values=df_screen.columns[1],
            title="Screening Outcome Distribution",
        )
        st.plotly_chart(fig_screen, use_container_width=True)
    else:
        st.info("No screening data available.")

    # Screening-by-outcome table
    st.subheader("Screening by Outcome")
    if screening_by_outcome_raw:
        df_sbo = pd.DataFrame(screening_by_outcome_raw)
        st.dataframe(df_sbo, use_container_width=True)
    else:
        st.info("No screening-by-outcome data available.")


# ═══════════════════════════════════════════════════════════════════════
#  SECTION 5 – Vital-sign review
# ═══════════════════════════════════════════════════════════════════════
elif SECTION == "Vital-sign review":
    st.header("Vital-Sign Review")
    st.warning(WARNING_VITALS)
    st.warning(WARNING_NO_PII)

    st.info(
        "Vital-sign review relies on aggregated thresholds. "
        "No patient-level traces are available in this demo dataset."
    )

    # Placeholder for future vital-sign aggregations
    st.subheader("Threshold Reference")
    st.markdown(
        """
        | Vital Sign | Exploratory Threshold | Notes |
        |------------|----------------------|-------|
        | Heart Rate | > 100 / > 60 bpm | Tachy / Bradycardia |
        | Systolic BP | > 140 / > 90 mmHg | Hypertensive range |
        | Respiratory Rate | > 20 / 12–20 bpm | Tachypnoea / Normal |
        | Temperature | > 38.0 °C | Febrile range |
        | SpO2 |  96 % | Hypoxaemia flag |

        *These thresholds are **exploratory only** and have not been
        clinically validated.*
        """
    )
