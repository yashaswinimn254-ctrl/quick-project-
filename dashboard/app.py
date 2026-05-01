from pathlib import Path

import pandas as pd
import streamlit as st


def load_data() -> pd.DataFrame:
    project_root = Path(__file__).resolve().parents[1]
    data_path = project_root / "data" / "processed_orders.csv"
    if not data_path.exists():
        raise FileNotFoundError(
            f"{data_path} not found. Run data_generator.py and preprocessing.py first."
        )
    return pd.read_csv(data_path)


def styled_section_heading(title: str, subtitle: str = "") -> None:
    st.markdown(f"### {title}")
    if subtitle:
        st.caption(subtitle)


def render_kpi_card(
    title: str,
    value: str,
    delta_text: str,
    card_class: str,
) -> None:
    st.markdown(
        f"""
        <div class="kpi-card {card_class}">
            <div class="kpi-title">{title}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-delta">{delta_text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_card_start() -> None:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)


def section_card_end() -> None:
    st.markdown("</div>", unsafe_allow_html=True)


def main() -> None:
    st.set_page_config(
        page_title="Quick Commerce Intelligence Dashboard",
        layout="wide",
    )
    # Extra top spacer prevents title clipping on some screen scales.
    st.markdown("<br>", unsafe_allow_html=True)
    st.title("🚀 Quick Commerce Delivery Intelligence")
    st.caption(
        "Operational analytics to optimize 10-minute SLA performance across locations, "
        "traffic conditions, and demand peaks."
    )
    st.markdown(
        """
        <style>
            .stApp {
                background: linear-gradient(140deg, #0f172a 0%, #1e293b 100%);
                font-family: "Inter", "Segoe UI", "Helvetica Neue", Arial, sans-serif;
                color: #e2e8f0;
            }
            .block-container {
                padding-top: 0.6rem;
                padding-bottom: 2.4rem;
                max-width: 1380px;
            }
            h1, h2, h3, h4, h5, h6, p, span, label {
                color: #e2e8f0 !important;
            }
            [data-testid="stSidebar"] {
                background: linear-gradient(180deg, #0b1223 0%, #111827 100%);
                border-right: 1px solid rgba(148, 163, 184, 0.22);
                padding-top: 1rem;
            }
            [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
                color: #cbd5e1 !important;
            }
            [data-testid="stSidebar"] .stMultiSelect {
                margin-bottom: 0.6rem;
            }
            [data-testid="stSidebar"] div[data-baseweb="select"] > div {
                background-color: rgba(2, 6, 23, 0.92) !important;
                border: 1px solid rgba(96, 165, 250, 0.35) !important;
                border-radius: 12px !important;
                min-height: 46px !important;
                box-shadow: inset 0 0 0 1px rgba(15, 23, 42, 0.7);
            }
            [data-testid="stSidebar"] div[data-baseweb="select"] input {
                color: #f1f5f9 !important;
                caret-color: #38bdf8 !important;
                background: transparent !important;
            }
            [data-testid="stSidebar"] div[data-baseweb="select"] input::placeholder {
                color: #94a3b8 !important;
                opacity: 1 !important;
            }
            [data-testid="stSidebar"] div[data-baseweb="select"] svg {
                fill: #cbd5e1 !important;
            }
            [data-baseweb="tag"] {
                background-color: rgba(59, 130, 246, 0.2) !important;
                border: 1px solid rgba(59, 130, 246, 0.45) !important;
                color: #dbeafe !important;
            }
            [data-baseweb="popover"] [role="listbox"] {
                background: #0f172a !important;
                border: 1px solid rgba(148, 163, 184, 0.25) !important;
            }
            [data-baseweb="popover"] > div {
                background: #0f172a !important;
                border: 1px solid rgba(148, 163, 184, 0.25) !important;
                border-radius: 12px !important;
                box-shadow: 0 14px 30px rgba(2, 6, 23, 0.55) !important;
            }
            [data-baseweb="popover"] [role="option"] {
                color: #e2e8f0 !important;
            }
            [data-baseweb="popover"] [aria-selected="true"] {
                background: rgba(59, 130, 246, 0.22) !important;
            }
            /* Portal-rendered dropdown menu overrides (global). */
            div[data-baseweb="popover"],
            div[data-baseweb="popover"] > div,
            ul[data-baseweb="menu"],
            [role="listbox"] {
                background-color: #0b1223 !important;
                color: #e2e8f0 !important;
                border-color: rgba(148, 163, 184, 0.28) !important;
            }
            ul[data-baseweb="menu"] li,
            [role="option"] {
                background-color: #0b1223 !important;
                color: #e2e8f0 !important;
            }
            ul[data-baseweb="menu"] li:hover,
            [role="option"]:hover {
                background-color: rgba(59, 130, 246, 0.22) !important;
                color: #f8fafc !important;
            }
            ul[data-baseweb="menu"] li[aria-selected="true"],
            [role="option"][aria-selected="true"] {
                background-color: rgba(59, 130, 246, 0.28) !important;
                color: #f8fafc !important;
            }
            [data-baseweb="select-no-results"],
            [data-baseweb="menu"] [aria-disabled="true"] {
                background: #0f172a !important;
                color: #94a3b8 !important;
            }
            [data-baseweb="select-no-results"] > div {
                color: #94a3b8 !important;
            }
            .stSelectbox label, .stMultiSelect label {
                color: #bfdbfe !important;
            }
            .hero-card {
                padding: 1rem 1.1rem;
                border-radius: 18px;
                border: 1px solid rgba(148, 163, 184, 0.25);
                background: rgba(30, 41, 59, 0.45);
                backdrop-filter: blur(12px);
                margin-bottom: 1rem;
                box-shadow: 0 8px 24px rgba(2, 6, 23, 0.35);
            }
            .kpi-card {
                border-radius: 16px;
                padding: 14px;
                backdrop-filter: blur(12px);
                box-shadow: 0 8px 24px rgba(2, 6, 23, 0.35);
                border: 1px solid rgba(148, 163, 184, 0.22);
                margin-bottom: 10px;
                transition: transform 0.25s ease, box-shadow 0.25s ease;
            }
            .kpi-card:hover {
                transform: translateY(-2px) scale(1.01);
                box-shadow: 0 0 0 1px rgba(125, 211, 252, 0.3), 0 10px 26px rgba(2, 6, 23, 0.45);
            }
            .kpi-neutral {
                background: linear-gradient(145deg, rgba(56, 189, 248, 0.22), rgba(59, 130, 246, 0.16));
            }
            .kpi-good {
                background: linear-gradient(145deg, rgba(34, 197, 94, 0.24), rgba(74, 222, 128, 0.14));
            }
            .kpi-warn {
                background: linear-gradient(145deg, rgba(248, 113, 113, 0.24), rgba(251, 146, 60, 0.14));
            }
            .kpi-info {
                background: linear-gradient(145deg, rgba(168, 85, 247, 0.24), rgba(139, 92, 246, 0.14));
            }
            .kpi-title {
                font-size: 0.95rem;
                color: #cbd5e1;
                font-weight: 600;
                margin-bottom: 2px;
            }
            .kpi-value {
                font-size: 1.65rem;
                color: #f8fafc;
                font-weight: 700;
                margin-bottom: 4px;
            }
            .kpi-delta {
                font-size: 0.82rem;
                color: #cbd5e1;
            }
            .section-card {
                background: rgba(30, 41, 59, 0.4);
                border-radius: 18px;
                border: 1px solid rgba(148, 163, 184, 0.22);
                box-shadow: 0 8px 26px rgba(2, 6, 23, 0.34);
                backdrop-filter: blur(12px);
                padding: 12px 14px 10px 14px;
                transition: transform 0.2s ease, box-shadow 0.2s ease;
            }
            .section-card:hover {
                transform: translateY(-1px);
                box-shadow: 0 0 0 1px rgba(96, 165, 250, 0.24), 0 12px 28px rgba(2, 6, 23, 0.42);
            }
            hr {
                border: none;
                border-top: 1px solid rgba(148, 163, 184, 0.22);
                margin: 1.05rem 0 1.05rem 0;
            }
            [data-testid="stAlert"] {
                border-radius: 12px;
                border: 1px solid rgba(148, 163, 184, 0.25);
            }
            [data-testid="stAlert"][kind="success"] {
                box-shadow: 0 0 20px rgba(34, 197, 94, 0.15);
            }
            [data-testid="stAlert"][kind="warning"] {
                box-shadow: 0 0 20px rgba(245, 158, 11, 0.16);
            }
            [data-testid="stAlert"][kind="error"] {
                box-shadow: 0 0 20px rgba(239, 68, 68, 0.16);
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="hero-card">
            <strong>SLA Command Center</strong><br/>
            Monitor operations, identify bottlenecks, and improve under-10-minute delivery outcomes.
        </div>
        """,
        unsafe_allow_html=True,
    )

    df = load_data()
    df["hour"] = pd.to_numeric(df["hour"], errors="coerce").fillna(0).astype(int)

    st.sidebar.header("⚙️ Filters")
    st.sidebar.caption("Tune the dashboard by geography and congestion profile.")
    st.sidebar.markdown("---")
    locations = sorted(df["location"].dropna().unique().tolist())
    traffic_levels = ["low", "medium", "high"]

    selected_locations = st.sidebar.multiselect(
        "📍 Location",
        options=locations,
        default=[],
        placeholder="Search and select locations",
    )
    selected_traffic = st.sidebar.multiselect(
        "🚦 Traffic",
        options=traffic_levels,
        default=[],
        placeholder="Search and select traffic levels",
    )
    st.sidebar.markdown("---")
    st.sidebar.caption("Tip: Keep all values selected for full command-center view.")

    # If no option is selected, keep all values for that filter.
    effective_locations = selected_locations if selected_locations else locations
    effective_traffic = selected_traffic if selected_traffic else traffic_levels

    filtered_df = df[
        df["location"].isin(effective_locations) & df["traffic"].isin(effective_traffic)
    ].copy()

    if filtered_df.empty:
        st.warning("No data matches the selected filters. Please update sidebar filters.")
        return

    # KPI section
    baseline_total_orders = len(df)
    baseline_sla_pct = df["is_sla_met"].mean() * 100
    baseline_avg_delivery = df["delivery_time_minutes"].mean()
    baseline_avg_pickup = df["pickup_delay"].mean()

    total_orders = len(filtered_df)
    sla_pct = filtered_df["is_sla_met"].mean() * 100
    avg_delivery_time = filtered_df["delivery_time_minutes"].mean()
    avg_pickup_delay = filtered_df["pickup_delay"].mean()

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    with kpi1:
        render_kpi_card(
            "🚀 Total Orders",
            f"{total_orders:,}",
            f"{total_orders - baseline_total_orders:+d} vs full dataset",
            "kpi-neutral",
        )
    with kpi2:
        render_kpi_card(
            "✅ SLA %",
            f"{sla_pct:.2f}%",
            f"{sla_pct - baseline_sla_pct:+.2f} pp vs baseline",
            "kpi-good" if sla_pct >= baseline_sla_pct else "kpi-warn",
        )
    with kpi3:
        render_kpi_card(
            "⏱ Avg Delivery Time",
            f"{avg_delivery_time:.2f} min",
            f"{avg_delivery_time - baseline_avg_delivery:+.2f} min vs baseline",
            "kpi-warn" if avg_delivery_time > baseline_avg_delivery else "kpi-good",
        )
    with kpi4:
        render_kpi_card(
            "📦 Avg Pickup Delay",
            f"{avg_pickup_delay:.2f} min",
            f"{avg_pickup_delay - baseline_avg_pickup:+.2f} min vs baseline",
            "kpi-info",
        )
    target_sla = 85.0
    st.caption(f"SLA benchmark progress: {sla_pct:.2f}% / {target_sla:.0f}% target")
    st.progress(min(max(sla_pct / target_sla, 0.0), 1.0))

    st.markdown("---")
    section_card_start()
    styled_section_heading(
        "📦 Delivery Performance",
        "Distribution of end-to-end order completion time (minutes).",
    )
    # Build histogram using pandas bins to avoid extra visualization libraries.
    binned = pd.cut(filtered_df["delivery_time_minutes"], bins=18)
    delivery_distribution = (
        binned.value_counts(sort=False)
        .rename_axis("delivery_time_range")
        .reset_index(name="orders")
    )
    delivery_distribution["delivery_time_range"] = delivery_distribution[
        "delivery_time_range"
    ].astype(str)
    st.vega_lite_chart(
        delivery_distribution,
        {
            "mark": {"type": "bar", "cornerRadiusTopLeft": 4, "cornerRadiusTopRight": 4},
            "encoding": {
                "x": {"field": "delivery_time_range", "type": "nominal", "sort": None, "title": "Delivery Time Bin"},
                "y": {"field": "orders", "type": "quantitative", "title": "Orders"},
                "color": {"value": "#a855f7"},
                "tooltip": [
                    {"field": "delivery_time_range", "type": "nominal", "title": "Bin"},
                    {"field": "orders", "type": "quantitative", "title": "Orders"},
                ],
            },
            "height": 320,
        },
        use_container_width=True,
    )
    st.caption(
        "Most orders cluster around moderate delivery times; long-tail delays point to "
        "operational bottlenecks."
    )
    section_card_end()

    st.markdown("---")
    section_card_start()
    styled_section_heading("⏱️ Time Analysis", "Demand and SLA behavior across day hours.")
    tcol1, tcol2 = st.columns(2)

    orders_by_hour = filtered_df.groupby("hour")["order_id"].count().reindex(
        range(24), fill_value=0
    )
    orders_by_hour = orders_by_hour.rename("orders").reset_index()
    sla_by_hour = filtered_df.groupby("hour")["is_sla_met"].mean().mul(100).reindex(
        range(24), fill_value=0
    )
    sla_by_hour = sla_by_hour.rename("sla_percent").reset_index()

    tcol1.markdown("**Orders by Hour**")
    tcol1.vega_lite_chart(
        orders_by_hour,
        {
            "mark": {"type": "line", "point": True, "strokeWidth": 3, "color": "#38bdf8"},
            "encoding": {
                "x": {"field": "hour", "type": "ordinal", "title": "Hour"},
                "y": {"field": "orders", "type": "quantitative", "title": "Orders"},
                "tooltip": [{"field": "hour", "type": "ordinal"}, {"field": "orders", "type": "quantitative"}],
            },
            "height": 280,
        },
        use_container_width=True,
    )

    tcol2.markdown("**SLA % by Hour**")
    tcol2.vega_lite_chart(
        sla_by_hour,
        {
            "mark": {"type": "bar", "cornerRadiusTopLeft": 3, "cornerRadiusTopRight": 3},
            "encoding": {
                "x": {"field": "hour", "type": "ordinal", "title": "Hour"},
                "y": {"field": "sla_percent", "type": "quantitative", "title": "SLA %"},
                "color": {"value": "#22c55e"},
                "tooltip": [{"field": "hour", "type": "ordinal"}, {"field": "sla_percent", "type": "quantitative"}],
            },
            "height": 280,
        },
        use_container_width=True,
    )
    section_card_end()

    st.markdown("---")
    section_card_start()
    styled_section_heading("📍 Location Analysis", "Comparative SLA quality across zones.")
    sla_by_location = filtered_df.groupby("location", as_index=False)["is_sla_met"].mean()
    sla_by_location["sla_percent"] = sla_by_location["is_sla_met"] * 100
    sla_by_location = sla_by_location.sort_values("sla_percent", ascending=False)
    st.vega_lite_chart(
        sla_by_location,
        {
            "mark": {"type": "bar", "cornerRadiusTopLeft": 4, "cornerRadiusTopRight": 4},
            "encoding": {
                "x": {"field": "location", "type": "nominal", "sort": None, "title": "Location"},
                "y": {"field": "sla_percent", "type": "quantitative", "title": "SLA %"},
                "color": {
                    "field": "location",
                    "type": "nominal",
                    "scale": {"range": ["#38bdf8", "#a855f7", "#22c55e"]},
                    "legend": None,
                },
                "tooltip": [{"field": "location", "type": "nominal"}, {"field": "sla_percent", "type": "quantitative"}],
            },
            "height": 300,
        },
        use_container_width=True,
    )

    best_location = sla_by_location.loc[sla_by_location["sla_percent"].idxmax(), "location"]
    worst_location = sla_by_location.loc[sla_by_location["sla_percent"].idxmin(), "location"]
    sla_spread = (
        sla_by_location["sla_percent"].max() - sla_by_location["sla_percent"].min()
    )
    st.write(f"Best location: **{best_location}**")
    st.write(f"Worst location: **{worst_location}**")
    st.caption(f"SLA spread across locations: {sla_spread:.2f} percentage points")
    section_card_end()

    st.markdown("---")
    section_card_start()
    styled_section_heading(
        "🚦 Traffic Impact Analysis",
        "Average delivery duration by congestion profile.",
    )
    traffic_order = {"low": 0, "medium": 1, "high": 2}
    traffic_delay = (
        filtered_df.groupby("traffic", as_index=False)["delivery_time_minutes"]
        .mean()
        .rename(columns={"delivery_time_minutes": "avg_delivery_minutes"})
    )
    traffic_delay["order"] = traffic_delay["traffic"].map(traffic_order).fillna(99)
    traffic_delay = traffic_delay.sort_values("order").drop(columns=["order"])
    st.vega_lite_chart(
        traffic_delay,
        {
            "mark": {"type": "bar", "cornerRadiusTopLeft": 4, "cornerRadiusTopRight": 4},
            "encoding": {
                "x": {"field": "traffic", "type": "nominal", "sort": ["low", "medium", "high"], "title": "Traffic"},
                "y": {"field": "avg_delivery_minutes", "type": "quantitative", "title": "Avg Delivery (min)"},
                "color": {
                    "field": "traffic",
                    "type": "nominal",
                    "scale": {"domain": ["low", "medium", "high"], "range": ["#22c55e", "#f59e0b", "#ef4444"]},
                    "legend": None,
                },
                "tooltip": [{"field": "traffic", "type": "nominal"}, {"field": "avg_delivery_minutes", "type": "quantitative"}],
            },
            "height": 280,
        },
        use_container_width=True,
    )
    section_card_end()

    st.markdown("---")
    section_card_start()
    styled_section_heading("🧠 Advanced Insights", "Actionable observations from live filters.")
    peak_hour = orders_by_hour.loc[orders_by_hour["orders"].idxmax(), "hour"]
    highest_delay_traffic = traffic_delay.loc[
        traffic_delay["avg_delivery_minutes"].idxmax(), "traffic"
    ]

    if sla_pct >= 80:
        st.success(f"✅ Strong SLA performance: **{sla_pct:.2f}%** for current filters.")
    else:
        st.warning(f"⚠️ SLA is below benchmark at **{sla_pct:.2f}%**. Optimization needed.")

    st.warning(f"🕒 Peak order hour: **{peak_hour:02d}:00** (plan fleet readiness).")

    if highest_delay_traffic == "high":
        st.error("🚨 Critical: **High traffic** is the strongest delay driver right now.")
    else:
        st.success(
            f"✅ Traffic risk is manageable; highest delay currently in **{highest_delay_traffic}** traffic."
        )

    st.warning(f"📍 Attention location: **{worst_location}** is lowest on SLA currently.")
    section_card_end()

    st.markdown("---")
    section_card_start()
    styled_section_heading("🏙️ Zone Efficiency", "Average delivery time by location.")
    avg_time_by_location = (
        filtered_df.groupby("location", as_index=False)["delivery_time_minutes"]
        .mean()
        .rename(columns={"delivery_time_minutes": "avg_delivery_minutes"})
        .sort_values("avg_delivery_minutes", ascending=False)
    )
    st.vega_lite_chart(
        avg_time_by_location,
        {
            "mark": {"type": "bar", "cornerRadiusTopLeft": 4, "cornerRadiusTopRight": 4},
            "encoding": {
                "x": {"field": "location", "type": "nominal", "sort": None, "title": "Location"},
                "y": {
                    "field": "avg_delivery_minutes",
                    "type": "quantitative",
                    "title": "Avg Delivery Time (min)",
                },
                "color": {
                    "field": "location",
                    "type": "nominal",
                    "scale": {"range": ["#22c55e", "#38bdf8", "#a855f7"]},
                    "legend": None,
                },
                "tooltip": [
                    {"field": "location", "type": "nominal"},
                    {"field": "avg_delivery_minutes", "type": "quantitative"},
                ],
            },
            "height": 280,
        },
        use_container_width=True,
    )
    section_card_end()


if __name__ == "__main__":
    main()
