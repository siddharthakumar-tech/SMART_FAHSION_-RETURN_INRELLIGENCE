# SMARTFashion Returns Intelligence

### An End-to-End Fashion Returns Analytics & Intelligence Platform

**SMARTFashion Returns Intelligence** is an end-to-end data engineering and business intelligence project designed to understand product returns in the fashion retail industry, identify the major reasons behind returns, quantify financial impact, and support data-driven business decisions.

Built using **Snowflake, SQL, Python, and Streamlit**, the project transforms synthetic retail data into meaningful business insights through a structured data pipeline, analytical data marts, interactive dashboards, and an experimental machine learning model.

---

## Project Objectives

The platform aims to answer five key business questions:

1. Which fashion categories and size labels have the highest return rates?
2. Are certain sellers associated with disproportionately high returns?
3. What percentage of refunds is caused by size mismatch, product defects, and description issues?
4. What is the financial impact of product returns on revenue?
5. What actions can management take to reduce return rates and refund costs?

## Project Architecture

The project follows a layered data engineering architecture:

**RAW → STAGING → CURATED → MART → STREAMLIT DASHBOARD**

- **RAW:** Stores the ingested source datasets.
- **STAGING:** Performs initial cleaning and standardization.
- **CURATED:** Organizes validated data into fact and dimension tables.
- **MART:** Produces business-ready analytical tables and KPIs.
- **DASHBOARD:** Presents insights through an interactive Streamlit application.

## Technology Stack

| Technology | Purpose |
|---|---|
| Snowflake | Cloud data warehouse |
| SQL | Data transformation, validation, and analytics |
| Python | Data generation and machine learning |
| Streamlit | Interactive business dashboard |
| Pandas | Data manipulation |
| Plotly | Interactive visualizations |
| Scikit-learn | Return prediction experiments |
| Git & GitHub | Version control |

## Data Model

The project uses a dimensional modelling approach with fact and dimension tables.

**Fact tables**
- FACT_ORDER
- FACT_ORDER_ITEM
- FACT_RETURN

**Dimension tables**
- DIM_PRODUCT
- DIM_SELLER
- DIM_SIZE_GUIDE

The analytical model supports product, seller, category, size, return reason, and financial performance analysis.

## Dataset Overview

The project uses synthetic fashion retail data generated with Python Faker.

| Dataset | Records |
|---|---:|
| Sellers | 50 |
| Products | 500 |
| Orders | 50,000 |
| Order Items | 100,000 |
| Returns | 14,239 |

The dataset includes fashion categories such as Shoes, Hoodies, T-Shirts, Jeans, Jackets, and Sportswear.

**Note:** All records are synthetic and intended for educational and demonstration purposes.

## Key Business Insights

The following results were obtained from the generated dataset:

| KPI | Result |
|---|---:|
| Delivered Units Sold | 85,233 |
| Returned Units | 14,239 |
| Overall Return Rate | 16.71% |
| Gross Revenue | ₹160,236,848.94 |
| Total Refunds | ₹24,234,709.02 |
| Net Revenue | ₹136,002,139.92 |

Net revenue is calculated after deducting valid refunds from gross revenue.

### Return Reasons

| Return Reason | Returned Units | Refund Share |
|---|---:|---:|
| Size Mismatch | 5,433 | 38.32% |
| Product Defect | 3,716 | 25.82% |
| Description Issue | 3,206 | 22.89% |
| Other | 1,884 | 12.97% |

**Key observation:** Size mismatch is the largest contributor to returns and refund value in this synthetic dataset.

### Business Recommendations

1. Improve size charts and product-specific sizing guidance.
2. Conduct targeted quality audits for sellers with higher return rates.
3. Improve product descriptions, images, and measurement accuracy.
4. Monitor return rates and refund values at category and seller levels.
5. Run controlled improvement pilots and measure their impact.

## Machine Learning – Return Prediction

An experimental machine learning component was developed to estimate the probability that a delivered order item will be returned.

**Prediction target:** Whether an order item is returned.

**Features include:**
- Product category
- Size label
- Seller tier
- Region
- Payment method
- List price and sale price
- Product quality score
- Description accuracy score
- Seller quality score

### Model Evaluation

A Logistic Regression model with class weighting was evaluated.

| Metric | Result |
|---|---:|
| Accuracy | 52.51% |
| Precision | 17.35% |
| Recall | 49.69% |
| F1 Score | 25.72% |
| ROC-AUC | 52.26% |

A Random Forest model was also evaluated.

**Important:** The current models show limited predictive performance and are experimental. They are not production-ready. Further feature engineering, model tuning, data improvements, and validation are required before operational use.

## Streamlit Dashboard

The dashboard provides six analytical sections:

1. Executive Overview
2. Category & Product Analysis
3. Seller Performance
4. Return Reasons
5. Size & Quality Analysis
6. Return Prediction & ML Insights

The dashboard connects to Snowflake and presents business KPIs, return trends, seller comparisons, refund analysis, and experimental ML outputs.

## Data Quality & Validation

Data quality and audit checks were implemented to validate:

- Referential integrity between orders, order items, products, and returns.
- Duplicate return records.
- Invalid return references.
- Refund amounts against eligible item values.
- Correct treatment of cancelled and unfulfilled orders.
- Revenue and refund reconciliation.
- MERGE behaviour and duplicate handling.

The return-rate denominator uses delivered units, excluding cancelled and unfulfilled orders.

## Snowflake Database

**Database:** `SMARTFASHION_RETURNS_INTELLIGENCE_DB`

**Schemas:**
- RAW
- STAGING
- CURATED
- MART
- AUDIT
- AUDIT_TESTING

The Streamlit application reads its analytical data from the MART schema.

## Getting Started

### Prerequisites

- Snowflake account
- Python 3.11
- Snowflake Streamlit support
- Required Python packages

### Python Dependencies

The application uses the dependencies declared in `pyproject.toml`:

- streamlit[snowflake]
- pandas
- plotly

### Snowflake Configuration

The project uses the following database:

`SMARTFASHION_RETURNS_INTELLIGENCE_DB`

Analytical schema:

`MART`

Warehouse:

`COMPUTE_WH`

To run the dashboard, deploy the Streamlit application in Snowflake with the appropriate package repository permissions and configuration.

**Note:** The SQL objects and source datasets must be created and loaded into your Snowflake account before running the dashboard.

## Project Structure

The repository can be organized as follows:

```text
SMARTFashion_Returns_Intelligence/
│
├── streamlit_app.py
├── streamlit.yml
├── pyproject.toml
│
├── .streamlit/
│   └── config.toml
│
├── sql/
│   ├── raw/
│   ├── staging/
│   ├── curated/
│   ├── mart/
│   └── audit/
│
├── data_generation/
│
├── ml/
│
├── documentation/
│
└── README.md
```

*The folders shown above are a suggested organization; include them only if they exist in your repository.*

## Learning Outcomes

This project demonstrates practical experience with:

- End-to-end data engineering workflows.
- Snowflake database and schema design.
- Dimensional modelling and analytical data marts.
- SQL transformations, joins, CTEs, and MERGE operations.
- Data quality testing and financial reconciliation.
- Interactive dashboard development.
- Machine learning model development and evaluation.
- Translating analytical results into business recommendations.

## Disclaimer

This project was developed for educational and portfolio demonstration purposes using synthetic data. Business findings and machine learning results should not be interpreted as real-world retail performance or production model outcomes.

---

**SMARTFashion Returns Intelligence**

*Turning fashion returns data into actionable business intelligence.*
