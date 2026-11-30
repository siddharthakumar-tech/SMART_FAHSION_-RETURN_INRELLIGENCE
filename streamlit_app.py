
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go



# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="SMARTFashion | Returns Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. PROFESSIONAL DARK THEME
# ============================================================

st.markdown("""
<style>
    /* Main application */
    .stApp {
        background-color: #0B1120;
        color: #F8FAFC;
    }

    [data-testid="stHeader"] {
        background-color: #0B1120;
    }

    [data-testid="stSidebar"] {
        background-color: #111C30;
        border-right: 1px solid #26364F;
    }

    [data-testid="stSidebar"] * {
        color: #E2E8F0;
    }

    /* Sidebar success message: dark text on the light-green alert */
    section[data-testid="stSidebar"] div[data-testid="stAlert"] p {
        color: #064E3B !important;
        font-weight: 600 !important;
    }

    /* Headings */
    h1 {
        color: #F8FAFC !important;
        font-size: 30px !important;
        font-weight: 750 !important;
    }

    h2 {
        color: #F8FAFC !important;
        font-size: 23px !important;
        font-weight: 700 !important;
    }

    h3 {
        color: #E2E8F0 !important;
        font-size: 18px !important;
        font-weight: 650 !important;
    }

    p, label, .stMarkdown {
        color: #CBD5E1;
    }

    /* KPI cards */
    .kpi-card {
        padding: 22px 20px;
        border-radius: 13px;
        min-height: 125px;
        border: 1px solid #334155;
        margin-bottom: 12px;
        box-shadow: 0 5px 16px rgba(0,0,0,0.22);
    }

    .kpi-label {
        color: #CBD5E1;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.8px;
        text-transform: uppercase;
        margin-bottom: 14px;
    }

    .kpi-value {
        color: #FFFFFF;
        font-size: 27px;
        font-weight: 800;
        line-height: 1.25;
        overflow-wrap: anywhere;
    }

    .kpi-blue {
        background: #172F50;
        border-left: 5px solid #60A5FA;
    }

    .kpi-teal {
        background: #123B3B;
        border-left: 5px solid #2DD4BF;
    }

    .kpi-purple {
        background: #30254F;
        border-left: 5px solid #A78BFA;
    }

    .kpi-amber {
        background: #493719;
        border-left: 5px solid #FBBF24;
    }

    .kpi-pink {
        background: #48263B;
        border-left: 5px solid #F472B6;
    }

    .kpi-green {
        background: #1D4034;
        border-left: 5px solid #34D399;
    }

    /* Section containers */
    .section-note {
        background: #17243A;
        border: 1px solid #334155;
        border-radius: 10px;
        padding: 15px 18px;
        color: #CBD5E1;
        margin-bottom: 16px;
    }

    .app-subtitle {
        color: #94A3B8;
        font-size: 14px;
        margin-top: -10px;
        margin-bottom: 22px;
    }

    /* Tables */
    [data-testid="stDataFrame"] {
        border: 1px solid #334155;
        border-radius: 10px;
    }

    /* Select boxes */
    div[data-baseweb="select"] > div {
        background-color: #1E293B;
        border-color: #475569;
    }

    /* Divider */
    hr {
        border-color: #334155;
    }

    /* Buttons */
    .stButton button {
        background-color: #2563EB;
        color: white;
        border: none;
        border-radius: 8px;
    }

    .stButton button:hover {
        background-color: #1D4ED8;
        color: white;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# 3. COLORS AND PLOTLY SETTINGS
# ============================================================

COLORS = {
    "blue": "#60A5FA",
    "teal": "#2DD4BF",
    "purple": "#A78BFA",
    "amber": "#FBBF24",
    "pink": "#F472B6",
    "green": "#34D399",
    "red": "#FB7185",
    "text": "#E2E8F0",
    "muted": "#94A3B8",
    "grid": "#334155",
    "background": "#111C30"
}

CHART_TEMPLATE = "plotly_dark"

px.defaults.template = CHART_TEMPLATE
px.defaults.color_discrete_sequence = [
    COLORS["blue"],
    COLORS["teal"],
    COLORS["purple"],
    COLORS["amber"],
    COLORS["pink"],
    COLORS["green"]
]


# ============================================================
# 4. SNOWFLAKE DATA LOADING - STREAMLIT IN SNOWFLAKE
# ============================================================

@st.cache_data(ttl=300, show_spinner="Loading Snowflake data...")
def load_table(table_name):

    # Streamlit in Snowflake container runtime connection.
    connection = st.connection("snowflake")
    session = connection.session()

    # All table names are defined in the fixed load_all_data() mapping below.
    query = f"""
        SELECT *
        FROM SMARTFASHION_RETURNS_INTELLIGENCE_DB.{table_name}
    """

    dataframe = session.sql(query).to_pandas()

    if dataframe is None:
        return pd.DataFrame()

    dataframe.columns = [
        str(column).upper() for column in dataframe.columns
    ]

    return dataframe


@st.cache_data(ttl=300, show_spinner="Loading all dashboard datasets...")
def load_all_data():

    tables = {
        "KPI": "MART.MART_RETURN_KPI",
        "CATEGORY": "MART.MART_CATEGORY_ANALYSIS",
        "SELLER": "MART.MART_SELLER_ANALYSIS",
        "REASON": "MART.MART_RETURN_REASON_ANALYSIS",
        "SIZE": "MART.MART_SIZE_ANALYSIS",
        "QUALITY": "MART.MART_PRODUCT_QUALITY_ANALYSIS",
        "ML_PREDICTIONS": "MART.ML_RETURN_PREDICTIONS",
        "ML_EVALUATION": "MART.ML_MODEL_EVALUATION"
    }

    result = {}

    for key, table_name in tables.items():
        result[key] = load_table(table_name)

    return result


# ============================================================
# 5. GENERAL HELPER FUNCTIONS
# ============================================================

def number_value(value, default=0):

    try:
        if pd.isna(value):
            return default
        return float(value)
    except (ValueError, TypeError):
        return default


def format_number(value):

    return f"{number_value(value):,.0f}"


def format_money(value):

    return f"{number_value(value):,.2f}"


def format_percentage(value):

    return f"{number_value(value):.2f}%"


def render_kpi(label, value, color_class):

    st.markdown(
        f"""
        <div class="kpi-card {color_class}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def section_heading(title, description=None):

    st.markdown(f"## {title}")

    if description:
        st.markdown(
            f'<div class="app-subtitle">{description}</div>',
            unsafe_allow_html=True
        )


def show_table(dataframe, height=350):

    if dataframe is None or dataframe.empty:
        st.info("No records available for this selection.")
        return

    st.dataframe(
        dataframe,
        use_container_width=True,
        hide_index=True,
        height=height
    )


def style_chart(fig, height=400):

    fig.update_layout(
        template=CHART_TEMPLATE,
        height=height,
        paper_bgcolor="#0B1120",
        plot_bgcolor="#111C30",
        font=dict(
            family="Arial",
            color="#E2E8F0",
            size=12
        ),
        title_font=dict(
            color="#F8FAFC",
            size=17
        ),
        xaxis=dict(
            gridcolor="#26364F",
            zerolinecolor="#26364F"
        ),
        yaxis=dict(
            gridcolor="#26364F",
            zerolinecolor="#26364F"
        ),
        legend=dict(
            font=dict(color="#CBD5E1")
        ),
        margin=dict(l=20, r=20, t=55, b=25)
    )

    return fig


def show_chart(fig, height=400):

    fig = style_chart(fig, height)

    st.plotly_chart(
        fig,
        use_container_width=True
    )


def filter_dataframe(dataframe, category=None, seller=None):

    result = dataframe.copy()

    if category and "CATEGORY" in result.columns:
        if category != "All":
            result = result[
                result["CATEGORY"] == category
            ]

    if seller and "SELLER_NAME" in result.columns:
        if seller != "All":
            result = result[
                result["SELLER_NAME"] == seller
            ]

    return result


# ============================================================
# 6. LOAD DATA
# ============================================================

try:

    data = load_all_data()

    kpi_df = data["KPI"]
    category_df = data["CATEGORY"]
    seller_df = data["SELLER"]
    reason_df = data["REASON"]
    size_df = data["SIZE"]
    quality_df = data["QUALITY"]
    ml_predictions_df = data["ML_PREDICTIONS"]
    ml_evaluation_df = data["ML_EVALUATION"]

except Exception as error:

    st.error("Unable to load dashboard data from Snowflake.")

    st.exception(error)

    st.info(
        "Check that the Streamlit app has access to "
        "SMARTFASHION_RETURNS_INTELLIGENCE_DB and its MART schema, "
        "and that all eight required MART tables exist, including " 
        "ML_RETURN_PREDICTIONS and ML_MODEL_EVALUATION."
    )

    st.stop()


# ============================================================
# 7. VALIDATE KPI DATA
# ============================================================

if kpi_df.empty:

    st.error("MART_RETURN_KPI contains no records.")
    st.stop()

kpi = kpi_df.iloc[0]

units_sold = number_value(kpi.get("UNITS_SOLD"))
units_returned = number_value(kpi.get("UNITS_RETURNED"))
return_rate = number_value(kpi.get("RETURN_RATE_PCT"))
gross_revenue = number_value(kpi.get("GROSS_REVENUE"))
total_refunds = number_value(kpi.get("TOTAL_REFUNDS"))
net_revenue = number_value(kpi.get("NET_REVENUE"))

size_mismatch_share = number_value(
    kpi.get("SIZE_MISMATCH_SHARE_PCT")
)


# ============================================================
# 8. APPLICATION HEADER
# ============================================================

st.markdown(
    """
    <h1>SMARTFashion Returns Intelligence</h1>
    <div class="app-subtitle">
        Fashion marketplace analytics | Returns, refunds,
        product quality and seller performance
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


# ============================================================
# 9. SIDEBAR NAVIGATION
# ============================================================

st.sidebar.markdown(
    """
    <h2 style="color:#F8FAFC;">SMARTFashion</h2>
    <p style="color:#94A3B8;font-size:12px;">
        RETURNS INTELLIGENCE PLATFORM
    </p>
    """,
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "Category & Product Analysis",
        "Seller Performance",
        "Return Reasons",
        "Size & Quality Analysis",
        "Return Prediction & ML Insights"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### DATA STATUS")

st.sidebar.success("Snowflake connection loaded")

st.sidebar.caption(
    "Source: SMARTFASHION_RETURNS_INTELLIGENCE_DB.MART"
)

if st.sidebar.button("Refresh dashboard data"):

    st.cache_data.clear()
    st.rerun()


# ============================================================
# 10. EXECUTIVE OVERVIEW
# ============================================================

if page == "Executive Overview":

    section_heading(
        "Executive Overview",
        "A consolidated view of sales, returns and financial exposure."
    )

    # KPI row 1
    row1 = st.columns(3)

    with row1[0]:
        render_kpi(
            "Units Sold",
            format_number(units_sold),
            "kpi-blue"
        )

    with row1[1]:
        render_kpi(
            "Units Returned",
            format_number(units_returned),
            "kpi-teal"
        )

    with row1[2]:
        render_kpi(
            "Return Rate",
            format_percentage(return_rate),
            "kpi-purple"
        )

    # KPI row 2
    row2 = st.columns(3)

    with row2[0]:
        render_kpi(
            "Gross Revenue",
            format_money(gross_revenue),
            "kpi-amber"
        )

    with row2[1]:
        render_kpi(
            "Total Refunds",
            format_money(total_refunds),
            "kpi-pink"
        )

    with row2[2]:
        render_kpi(
            "Net Revenue",
            format_money(net_revenue),
            "kpi-green"
        )

    st.divider()

    # Category chart
    section_heading("Category Performance")

    if not category_df.empty:

        chart_data = category_df.sort_values(
            "RETURN_RATE_PCT",
            ascending=False
        )

        col1, col2 = st.columns(2)

        with col1:

            fig = px.bar(
                chart_data,
                x="CATEGORY",
                y="RETURN_RATE_PCT",
                title="Return Rate by Category",
                color="RETURN_RATE_PCT",
                color_continuous_scale="Teal"
            )

            fig.update_layout(
                coloraxis_showscale=False,
                yaxis_title="Return Rate (%)",
                xaxis_title=""
            )

            show_chart(fig)

        with col2:

            fig = px.bar(
                chart_data,
                x="CATEGORY",
                y="TOTAL_REFUNDS",
                title="Refund Amount by Category",
                color="TOTAL_REFUNDS",
                color_continuous_scale="Sunset"
            )

            fig.update_layout(
                coloraxis_showscale=False,
                yaxis_title="Refund Amount",
                xaxis_title=""
            )

            show_chart(fig)

        st.markdown("### Category Summary")
        show_table(chart_data)

    # Return reason chart
    if not reason_df.empty:

        st.divider()
        section_heading("Return Reason Distribution")

        fig = px.pie(
            reason_df,
            names="REASON_CODE",
            values="RETURNED_UNITS",
            title="Returned Units by Reason",
            hole=0.55
        )

        show_chart(fig)


# ============================================================
# 11. CATEGORY AND PRODUCT ANALYSIS
# ============================================================

elif page == "Category & Product Analysis":

    section_heading(
        "Category & Product Analysis",
        "Identify categories with high return rates and refund exposure."
    )

    if category_df.empty:

        st.warning("Category analysis data is unavailable.")

    else:

        categories = ["All"] + sorted(
            category_df["CATEGORY"].dropna().unique().tolist()
        )

        selected_category = st.selectbox(
            "Select Category",
            categories
        )

        filtered = filter_dataframe(
            category_df,
            category=selected_category
        )

        if not filtered.empty:

            c1, c2, c3 = st.columns(3)

            with c1:
                render_kpi(
                    "Units Sold",
                    format_number(filtered["UNITS_SOLD"].sum()),
                    "kpi-blue"
                )

            with c2:
                render_kpi(
                    "Units Returned",
                    format_number(filtered["UNITS_RETURNED"].sum()),
                    "kpi-teal"
                )

            with c3:
                weighted_rate = (
                    filtered["UNITS_RETURNED"].sum()
                    / filtered["UNITS_SOLD"].sum() * 100
                    if filtered["UNITS_SOLD"].sum() else 0
                )

                render_kpi(
                    "Return Rate",
                    format_percentage(weighted_rate),
                    "kpi-purple"
                )

            st.divider()

            left, right = st.columns(2)

            with left:

                fig = px.bar(
                    filtered,
                    x="CATEGORY",
                    y="RETURN_RATE_PCT",
                    color="CATEGORY",
                    title="Return Rate by Category"
                )

                show_chart(fig)

            with right:

                fig = px.bar(
                    filtered,
                    x="CATEGORY",
                    y="TOTAL_REFUNDS",
                    color="CATEGORY",
                    title="Refund Exposure by Category"
                )

                show_chart(fig)

            st.markdown("### Category Details")
            show_table(filtered)


# ============================================================
# 12. SELLER PERFORMANCE
# ============================================================

elif page == "Seller Performance":

    section_heading(
        "Seller Performance",
        "Compare seller return rates, returned units and refund exposure."
    )

    if seller_df.empty:

        st.warning("Seller analysis data is unavailable.")

    else:

        minimum_sales = st.slider(
            "Minimum units sold",
            min_value=0,
            max_value=1000,
            value=100,
            step=50
        )

        filtered = seller_df[
            seller_df["UNITS_SOLD"] >= minimum_sales
        ].copy()

        if not filtered.empty:

            filtered = filtered.sort_values(
                "RETURN_RATE_PCT",
                ascending=False
            )

            left, right = st.columns(2)

            with left:

                fig = px.bar(
                    filtered.head(10),
                    x="SELLER_NAME",
                    y="RETURN_RATE_PCT",
                    color="RETURN_RATE_PCT",
                    color_continuous_scale="Reds",
                    title="Top 10 Sellers by Return Rate"
                )

                fig.update_layout(
                    xaxis_tickangle=-45,
                    coloraxis_showscale=False
                )

                show_chart(fig, 480)

            with right:

                fig = px.bar(
                    filtered.nlargest(10, "TOTAL_REFUNDS"),
                    x="SELLER_NAME",
                    y="TOTAL_REFUNDS",
                    title="Top 10 Sellers by Refund Amount",
                    color="TOTAL_REFUNDS",
                    color_continuous_scale="Sunset"
                )

                fig.update_layout(
                    xaxis_tickangle=-45,
                    coloraxis_showscale=False
                )

                show_chart(fig, 480)

            st.markdown("### Seller Details")
            show_table(filtered)

            st.caption(
                "Seller return rates indicate association, not proof "
                "that seller practices caused the returns. "
                "The minimum-sales filter helps reduce small-sample bias."
            )

        else:

            st.info("No sellers meet the selected minimum sales threshold.")


# ============================================================
# 13. RETURN REASONS
# ============================================================

elif page == "Return Reasons":

    section_heading(
        "Return Reasons & Refund Analysis",
        "Understand why customers return products and how refunds are distributed."
    )

    if reason_df.empty:

        st.warning("Return reason data is unavailable.")

    else:

        col1, col2 = st.columns(2)

        with col1:

            fig = px.pie(
                reason_df,
                names="REASON_CODE",
                values="RETURNED_UNITS",
                title="Returned Units by Reason",
                hole=0.5
            )

            show_chart(fig)

        with col2:

            fig = px.bar(
                reason_df,
                x="REASON_CODE",
                y="TOTAL_REFUNDS",
                title="Refund Amount by Return Reason",
                color="REASON_CODE"
            )

            fig.update_layout(
                xaxis_tickangle=-20,
                showlegend=False
            )

            show_chart(fig)

        st.markdown("### Return Reason Details")
        show_table(reason_df)

        st.caption(
            "Size mismatch unit share and size mismatch refund-dollar "
            "share are different measures. Use REFUND_SHARE_PCT in "
            "the table to interpret the refund-dollar distribution."
        )


# ============================================================
# 14. SIZE AND QUALITY ANALYSIS
# ============================================================

elif page == "Size & Quality Analysis":

    section_heading(
        "Size & Product Quality Analysis",
        "Explore size-related returns and the relationship between "
        "product scores and return rates."
    )

    # Size analysis
    if not size_df.empty:

        st.markdown("### Size Analysis")

        size_summary = (
            size_df.groupby("SIZE_LABEL", as_index=False)
            .agg({
                "UNITS_SOLD": "sum",
                "UNITS_RETURNED": "sum",
                "SIZE_MISMATCH_UNITS": "sum"
            })
        )

        size_summary["RETURN_RATE_PCT"] = (
            size_summary["UNITS_RETURNED"]
            / size_summary["UNITS_SOLD"] * 100
        )

        size_summary = size_summary.sort_values(
            "RETURN_RATE_PCT",
            ascending=False
        )

        col1, col2 = st.columns(2)

        with col1:

            fig = px.bar(
                size_summary,
                x="SIZE_LABEL",
                y="RETURN_RATE_PCT",
                title="Return Rate by Size",
                color="RETURN_RATE_PCT",
                color_continuous_scale="Teal"
            )

            fig.update_layout(coloraxis_showscale=False)

            show_chart(fig)

        with col2:

            fig = px.bar(
                size_summary,
                x="SIZE_LABEL",
                y="SIZE_MISMATCH_UNITS",
                title="Size Mismatch Returns by Size",
                color="SIZE_MISMATCH_UNITS",
                color_continuous_scale="Purples"
            )

            fig.update_layout(coloraxis_showscale=False)

            show_chart(fig)

        show_table(size_summary)

    else:

        st.warning("Size analysis data is unavailable.")

    st.divider()

    # Product quality analysis
    if not quality_df.empty:

        st.markdown("### Product Quality Analysis")

        quality_data = quality_df.copy()

        quality_data["QUALITY_BAND"] = pd.cut(
            quality_data["PRODUCT_QUALITY_SCORE"],
            bins=[-0.001, 0.65, 0.80, 1.001],
            labels=[
                "LOW QUALITY",
                "MEDIUM QUALITY",
                "HIGH QUALITY"
            ]
        )

        quality_summary = (
            quality_data.groupby(
                "QUALITY_BAND",
                observed=False,
                as_index=False
            )
            .agg({
                "PRODUCT_ID": "count",
                "UNITS_SOLD": "sum",
                "UNITS_RETURNED": "sum",
                "DEFECT_RETURNS": "sum"
            })
        )

        quality_summary["RETURN_RATE_PCT"] = (
            quality_summary["UNITS_RETURNED"]
            / quality_summary["UNITS_SOLD"] * 100
        )

        fig = px.bar(
            quality_summary,
            x="QUALITY_BAND",
            y="RETURN_RATE_PCT",
            color="QUALITY_BAND",
            title="Return Rate by Product Quality Band"
        )

        show_chart(fig)

        st.markdown("### Quality Band Details")
        show_table(quality_summary)

        st.caption(
            "Quality score bands are analytical groupings. "
            "The relationship is observational and does not establish causation."
        )

        with st.expander("View product-level quality records"):

            show_table(
                quality_data.sort_values(
                    "RETURN_RATE_PCT",
                    ascending=False
                ),
                height=450
            )

    else:

        st.warning("Product quality analysis data is unavailable.")



# ============================================================
# 15. RETURN PREDICTION & ML INSIGHTS
# ============================================================

elif page == "Return Prediction & ML Insights":

    section_heading(
        "Return Prediction & ML Insights",
        "Explore the saved Logistic Regression predictions and evaluate "
        "how well the experimental model identifies returned order items."
    )

    if ml_predictions_df.empty:
        st.warning("ML_RETURN_PREDICTIONS contains no prediction records.")
        st.stop()

    if ml_evaluation_df.empty:
        st.warning("ML_MODEL_EVALUATION contains no evaluation record.")
        st.stop()

    required_prediction_columns = {
        "ORDER_ITEM_ID",
        "ACTUAL_RETURNED",
        "PREDICTED_RETURNED",
        "RETURN_PROBABILITY",
        "MODEL_NAME"
    }

    missing_prediction_columns = (
        required_prediction_columns - set(ml_predictions_df.columns)
    )

    if missing_prediction_columns:
        st.error(
            "The prediction table is missing required columns: "
            + ", ".join(sorted(missing_prediction_columns))
        )
        st.stop()

    # Work on a copy so the Snowflake-loaded dataframe is not modified.
    ml_df = ml_predictions_df.copy()

    ml_df["ACTUAL_RETURNED"] = (
        pd.to_numeric(ml_df["ACTUAL_RETURNED"], errors="coerce")
        .fillna(0)
        .astype(int)
    )

    ml_df["PREDICTED_RETURNED"] = (
        pd.to_numeric(ml_df["PREDICTED_RETURNED"], errors="coerce")
        .fillna(0)
        .astype(int)
    )

    ml_df["RETURN_PROBABILITY"] = pd.to_numeric(
        ml_df["RETURN_PROBABILITY"],
        errors="coerce"
    )

    ml_df = ml_df.dropna(subset=["RETURN_PROBABILITY"])

    if ml_df.empty:
        st.warning("No usable prediction probabilities were found.")
        st.stop()

    evaluation = ml_evaluation_df.iloc[0]

    # Evaluation values are stored as decimal fractions, e.g. 0.5251.
    accuracy = number_value(evaluation.get("ACCURACY"))
    precision = number_value(evaluation.get("PRECISION"))
    recall = number_value(evaluation.get("RECALL"))
    f1_score = number_value(evaluation.get("F1_SCORE"))
    roc_auc = number_value(evaluation.get("ROC_AUC"))
    test_records = int(number_value(
        evaluation.get("TEST_RECORDS"),
        default=len(ml_df)
    ))

    actual_returns = int(ml_df["ACTUAL_RETURNED"].sum())
    predicted_returns = int(ml_df["PREDICTED_RETURNED"].sum())
    total_predictions = len(ml_df)
    average_probability = ml_df["RETURN_PROBABILITY"].mean() * 100

    model_name = str(
        evaluation.get("MODEL_NAME", ml_df["MODEL_NAME"].iloc[0])
    )

    st.markdown(
        f'<div class="section-note">'
        f'<b>Model:</b> {model_name} &nbsp; | &nbsp; '
        f'<b>Prediction records:</b> {format_number(total_predictions)} '
        f'&nbsp; | &nbsp; <b>Evaluation records:</b> '
        f'{format_number(test_records)}'
        f'</div>',
        unsafe_allow_html=True
    )

    # Saved model evaluation metrics.
    st.markdown("### Model Performance")

    metric_cols = st.columns(5)

    with metric_cols[0]:
        render_kpi("Accuracy", format_percentage(accuracy * 100), "kpi-blue")

    with metric_cols[1]:
        render_kpi("Precision", format_percentage(precision * 100), "kpi-purple")

    with metric_cols[2]:
        render_kpi("Recall", format_percentage(recall * 100), "kpi-teal")

    with metric_cols[3]:
        render_kpi("F1-score", format_percentage(f1_score * 100), "kpi-amber")

    with metric_cols[4]:
        render_kpi("ROC-AUC", format_percentage(roc_auc * 100), "kpi-pink")

    st.caption(
        "These are the saved evaluation metrics from ML_MODEL_EVALUATION. "
        "They describe the experimental Logistic Regression model on "
        "the held-out test dataset."
    )

    st.divider()

    # Prediction outcome summary.
    st.markdown("### Actual vs Predicted Outcomes")

    outcome_cols = st.columns(4)

    with outcome_cols[0]:
        render_kpi(
            "Test Order Items",
            format_number(total_predictions),
            "kpi-blue"
        )

    with outcome_cols[1]:
        render_kpi(
            "Actual Returns",
            format_number(actual_returns),
            "kpi-teal"
        )

    with outcome_cols[2]:
        render_kpi(
            "Predicted Returns",
            format_number(predicted_returns),
            "kpi-purple"
        )

    with outcome_cols[3]:
        render_kpi(
            "Average Return Probability",
            format_percentage(average_probability),
            "kpi-amber"
        )

    outcome_summary = pd.DataFrame({
        "OUTCOME": ["Actual returns", "Predicted returns"],
        "ORDER_ITEMS": [actual_returns, predicted_returns]
    })

    left, right = st.columns(2)

    with left:
        fig = px.bar(
            outcome_summary,
            x="OUTCOME",
            y="ORDER_ITEMS",
            color="OUTCOME",
            title="Actual vs Predicted Return Counts",
            text="ORDER_ITEMS"
        )
        fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="Order items")
        show_chart(fig)

    with right:
        fig = px.histogram(
            ml_df,
            x="RETURN_PROBABILITY",
            nbins=30,
            title="Distribution of Predicted Return Probabilities",
            labels={"RETURN_PROBABILITY": "Predicted probability"}
        )
        fig.update_layout(
            xaxis_title="Predicted return probability",
            yaxis_title="Number of order items"
        )
        show_chart(fig)

    st.divider()

    # Confusion matrix derived from the saved actual and predicted labels.
    st.markdown("### Confusion Matrix")

    confusion = pd.crosstab(
        ml_df["ACTUAL_RETURNED"],
        ml_df["PREDICTED_RETURNED"]
    ).reindex(index=[0, 1], columns=[0, 1], fill_value=0)

    confusion.index = ["Actual: Not Returned", "Actual: Returned"]
    confusion.columns = ["Predicted: Not Returned", "Predicted: Returned"]

    fig = go.Figure(
        data=go.Heatmap(
            z=confusion.values,
            x=confusion.columns.tolist(),
            y=confusion.index.tolist(),
            text=confusion.values,
            texttemplate="%{text:,}",
            colorscale="Blues",
            showscale=True
        )
    )

    fig.update_layout(
        title="Actual vs Predicted Classification",
        xaxis_title="Model prediction",
        yaxis_title="Actual outcome"
    )

    show_chart(fig, 350)
    show_table(confusion.reset_index().rename(columns={"index": "ACTUAL_OUTCOME"}))

    st.divider()

    # Highest predicted probabilities are shown as review candidates only.
    st.markdown("### Highest Predicted Return Probabilities")

    top_n = st.slider(
        "Number of order items to display",
        min_value=5,
        max_value=50,
        value=20,
        step=5
    )

    review_candidates = (
        ml_df.sort_values("RETURN_PROBABILITY", ascending=False)
        .head(top_n)
        .copy()
    )

    review_candidates["RETURN_PROBABILITY_PCT"] = (
        review_candidates["RETURN_PROBABILITY"] * 100
    ).round(2)

    show_table(
        review_candidates[
            [
                "ORDER_ITEM_ID",
                "ACTUAL_RETURNED",
                "PREDICTED_RETURNED",
                "RETURN_PROBABILITY_PCT",
                "MODEL_NAME"
            ]
        ],
        height=420
    )

    st.info(
        "Interpretation: this is an experimental model, not a reliable "
        "operational risk-scoring system. Its ROC-AUC is close to 0.50, "
        "so its ability to distinguish returned from non-returned items "
        "is limited. Use these results for learning and analysis only; "
        "do not automatically block orders, penalise sellers or make "
        "customer-level decisions from these predictions."
    )


# ============================================================
# 16. FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#64748B;
        font-size:12px;
        padding:12px;
    ">
        SMARTFashion Returns Intelligence |
        Snowflake Data Warehouse |
        Streamlit Analytics Dashboard
    </div>
    """,
    unsafe_allow_html=True
)
