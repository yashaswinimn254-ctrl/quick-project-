# Quick Commerce Project: 10-Minute Delivery SLA Analysis

A professional end-to-end Python data science project to evaluate and monitor 10-minute delivery performance in quick commerce workflows (similar to Zepto/Blinkit).

## Problem Statement

Quick commerce businesses promise ultra-fast delivery, but meeting a strict 10-minute SLA is operationally challenging. This project simulates order operations and analyzes which conditions (traffic, location, time, pickup delay) impact SLA outcomes.

## Key Features

- Synthetic data generation for 1,000 quick-commerce orders
- Data preprocessing and feature engineering for SLA analysis
- Exploratory data analysis (EDA) with visual insights
- Machine learning classifier to predict SLA success (`is_sla_met`)
- Streamlit dashboard for business-facing SLA monitoring

## Tech Stack

- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Scikit-learn
- Streamlit

## Project Structure

```text
quick-commerce-project/
├── data/
│   ├── orders.csv
│   └── processed_orders.csv
├── src/
│   ├── data_generator.py
│   ├── preprocessing.py
│   └── model.py
├── dashboard/
│   └── app.py
├── notebooks/
│   └── eda.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How To Run

1. Clone the repository:

   ```bash
   git clone <your-repository-url>
   cd quick-commerce-project
   ```

2. (Recommended) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Generate synthetic order data:

   ```bash
   python src/data_generator.py
   ```

5. Preprocess data and create model features:

   ```bash
   python src/preprocessing.py
   ```

6. Run EDA charts:

   ```bash
   python notebooks/eda.py
   ```

7. Train and evaluate model:

   ```bash
   python src/model.py
   ```

8. Launch dashboard:

   ```bash
   streamlit run dashboard/app.py
   ```

## Sample Insights (Current Synthetic Run)

- Overall SLA met rate: **62.3%**
- Average end-to-end delivery time: **9.63 minutes**
- Location-wise SLA met rates:
  - **BTM:** 62.7%
  - **Whitefield:** 62.32%
  - **Indiranagar:** 62.03%
- Random Forest model accuracy: **0.92**

## GitHub Upload Guide (Public Repository)

1. Create a new public repository on GitHub (for example: `quick-commerce-project`).
2. In your project folder, run:

   ```bash
   git init
   git add .
   git commit -m "Initial commit: quick commerce SLA analysis project"
   git branch -M main
   git remote add origin https://github.com/<your-username>/quick-commerce-project.git
   git push -u origin main
   ```

3. Your public repository link will be:

   `https://github.com/<your-username>/quick-commerce-project`

## How To Share With Mentor / External Guide

- Share the GitHub repository URL (recommended primary sharing method)
- Include a brief note on project objective, setup, and key insights from this README
- Optionally deploy the dashboard and share a live demo link (see below)

## Optional Streamlit Deployment

You can deploy `dashboard/app.py` on [Streamlit Community Cloud](https://streamlit.io/cloud):

1. Push this project to a public GitHub repo
2. Log in to Streamlit Community Cloud
3. Create a new app linked to your repo
4. Set main file path to: `dashboard/app.py`
5. Deploy and share the generated public app URL
