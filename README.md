# Customer Support Analytics

## 📌 Project Overview

This project is an end-to-end Data Analytics and Data Science solution focused on optimizing customer support processes in an insurance company.

The project was developed as part of a Data Science training program (Weiterbildung) and presented in German.

It combines Data Engineering, Data Analysis, Data Science and Business Intelligence to transform customer support from a reactive to a proactive system.

---

## 🎯 Objectives

- Analyze customer support performance
- Identify operational bottlenecks (SLA, waiting times, workload)
- Improve decision-making through data insights
- Enable proactive planning through forecasting

---

## ⚙️ Data Generation

Since no real company data was available, a synthetic dataset of 10,000 support tickets was created.

The dataset simulates real-world customer support processes based on defined assumptions:

- Ticket distribution over a full year (07:00–18:00)
- Different ticket categories and complexity levels
- Agents with different experience levels (Junior vs Senior)
- Senior agents are more efficient (~20%)
- Escalated tickets are handled by senior agents
- SLA defined as waiting time > 30 minutes
- Customer satisfaction available only for resolved tickets

---

## 🔄 ETL Pipeline

The ETL process includes:

### Extract
- Loading generated raw data (`generate_data.py`)

### Transform
- Data cleaning and validation
- Creation of time-based features:
  - Week, month, weekday, time slot
- SLA calculation
- Feature engineering

### Load
- Final dataset prepared for analysis (`tickets_final.csv`)

---

## 📊 Data Analysis

Key analysis dimensions include:

- Ticket volume over time
- Waiting and handling times
- SLA performance
- Customer satisfaction
- Agent performance (Junior vs Senior)

---

## 🤖 Data Science

A time series approach was applied to analyze trends and future risks:

- Weekly aggregation of ticket volume
- Moving Average for trend detection
- Forecasting based on trend continuation
- Operational risk analysis

---

## ⚠️ Operational Risk Model

A simplified model was implemented to identify critical situations:

- Capacity level defined based on average workload
- Identification of overload periods
- Overload increases the probability of SLA violations
- Enables early detection of risk situations

---

## 📊 Power BI Dashboards

The project includes three interactive dashboards based on a star schema data model.

### 🟢 1. Operational Dashboard
Focus: Monitoring daily operations and SLA performance

KPIs:
- Total ticket volume (10,000)
- Average handling time (~29.66 min)
- SLA compliance (~50.58%)
- Customer satisfaction (~3.01)

Insights:
- Peak hours increase SLA violations
- Workload differs across time slots

---

### 🟡 2. Marketing & Customer Experience Dashboard
Focus: Customer behavior and churn risk

KPIs:
- Customer satisfaction
- New contracts vs cancellations
- Churn risk

Insights:
- Churn risk exceeds new customer acquisition
- Waiting time strongly impacts satisfaction
- Channel preference varies by age group

---

### 🔴 3. Management & HR Dashboard
Focus: Performance and resource management

KPIs:
- Escalation rate (~9.70%)
- Resolution rate (~60.61%)
- SLA compliance (~50.58%)
- Agent capacity

Insights:
- Senior agents are more efficient
- High workload negatively impacts service quality
- Performance differences can be analyzed

---

## 📈 Key Business Insights

- SLA compliance is critical (~50%)
- Customer satisfaction is moderate (~3.0)
- Peak hours significantly increase workload and SLA violations
- Senior agents are more efficient
- Technical issues require the longest handling time
- Churn risk exceeds new customer acquisition

---

## 💡 Recommendations

### Operational
- Improve ticket distribution
- Prioritize SLA-critical cases
- Assign senior agents to complex tickets
- Optimize staffing during peak hours

### Strategic
- Introduce self-service solutions (FAQ, chatbot)
- Improve technical support processes
- Implement proactive churn detection
- Enable continuous SLA monitoring

---

## 🧱 Data Model

The data model follows a star schema structure implemented directly in Power BI:

- Fact table: support tickets
- Dimension tables:
  - Agent (experience level)
  - Customer (demographics)
  - Category (ticket classification)
  - Calendar (time dimensions)

This structure ensures efficient and scalable analysis.

---

## 📁 Project Structure
customer-support/
│
├── data/
│   ├── raw/
│   ├── analytics_ready/
│
├── etl/
│   ├── generate_data.py
│   ├── etl_pipeline.py
│   ├── analysis.py
│
├── notebooks/
│   ├── forecasting.py
│
├── outputs/
│   ├── moving_average.png
│   ├── forecast_risk.png
│
├── reports/
│   ├── presentation.pptx
│   ├── dashboard.pbix
│
├── README.md
├── requirements.txt

---

## 📊 Outputs

Generated visualizations include:

- Moving Average trend analysis
- Forecast with capacity and overload detection
- Optional SLA risk visualization

---

## 🛠️ Technologies

- Python (pandas, numpy, matplotlib)
- Power BI (Data model + dashboards)
- DAX (KPIs and measures)
- ETL pipeline
- Time series analysis

---

## 🎓 Context

This project was developed as part of a Data Science training program (Weiterbildung) and presented in German.

---

## 📎 Author

## 👥 Project Team

- Fatmire Kamberi – Business Analysis & Storytelling
- Amaya Zorrilla Echarri – Data Engineering & Data Science
- Beini Bian – Data Analysis & Power BI Dashboards
