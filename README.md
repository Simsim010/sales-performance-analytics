# 📊 Sales Performance Analytics

[🚀 Live Demo – Streamlit Dashboard](https://sales-performance-analytics-s.streamlit.app/)

An interactive sales analytics and business intelligence dashboard built with **Python, Pandas, Matplotlib, Seaborn, and Streamlit**.

The project analyzes sales performance, profitability, customer behavior, regional performance, product categories, and the impact of discounts on profitability using the Superstore dataset.

---

## 🚀 Project Overview

The goal of this project is to transform raw sales data into meaningful business insights through exploratory data analysis and an interactive dashboard.

The project focuses on answering questions such as:

- Which regions generate the highest sales and profit?
- Which product categories are the most profitable?
- Which sub-categories generate losses?
- How do discounts affect profitability?
- Which customers generate the highest revenue?
- Which customers generate the highest profit?
- How does sales performance change over time?

---

## 🛠️ Technologies

- **Python**
- **Pandas**
- **NumPy**
- **Matplotlib**
- **Seaborn**
- **Streamlit**
- **Jupyter Notebook**
- **Git & GitHub**

---

## 📁 Project Structure

```text
sales-performance-analytics/
│
├── app/
│   └── app.py
│
├── data/
│   └── sample_-_superstore.xls
│
├── notebooks/
│   └── sales_analysis.ipynb
│
├── results/
│   ├── monthly_sales_trend.png
│   ├── monthly_profit_trend.png
│   ├── sales_by_category.png
│   ├── profit_by_category.png
│   ├── profit_by_subcategory.png
│   └── discount_vs_profit_margin.png
│
├── src/
│
├── README.md
└── requirements.txt
```

---

## 📊 Dataset

The project uses the **Superstore Sales Dataset**, containing information about:

- Orders
- Customers
- Products
- Categories
- Regions
- Sales
- Quantity
- Discounts
- Profit
- Order and shipping dates

The dataset contains **10,194 records and 21 columns**.

---

## 📈 Key Metrics

The overall dataset analysis produced the following results:

| Metric | Value |
|---|---:|
| Total Sales | $2,326,534.35 |
| Total Profit | $292,296.81 |
| Products Sold | 38,654 |
| Orders | 5,111 |
| Customers | 804 |
| Profit Margin | 12.56% |

---

## 🔎 Key Findings

### 🌎 Regional Performance

The **West region** generated the highest sales and profit.

The **Central region** requires further attention because its profit margin is significantly lower than the other regions.

### 📦 Category Performance

**Technology** generated the highest sales and profit.

Although **Furniture** generated substantial sales, its profit margin was significantly lower than Technology and Office Supplies.

### 💰 Sub-Category Profitability

Several sub-categories generated negative profit.

The most notable example is **Tables**, which generated significant sales but resulted in a negative profit.

On the other hand, **Copiers, Phones, and Accessories** were among the most profitable sub-categories.

### 💸 Discount Impact

The analysis shows that high discount levels are associated with significantly lower profitability.

Discounts of **30% and above** resulted in negative overall profitability in the analyzed data.

This suggests that discount strategies should be carefully evaluated based on their impact on profit rather than sales volume alone.

### 👥 Customer Performance

Customer-level analysis demonstrates that high sales volume does not always correspond to high profitability.

Therefore, customers should be evaluated using both **revenue and profit**.

---

## 🖥️ Interactive Dashboard

The project includes an interactive Streamlit dashboard with:

- KPI cards
- Sales and profit trends
- Region analysis
- Category analysis
- Sub-category profitability
- Discount analysis
- Customer performance
- Interactive filters
- Business insights
- Filtered dataset exploration

---

## ▶️ Run the Project Locally

Clone the repository:

```bash
git clone https://github.com/Simsim010/sales-performance-analytics.git
```

Navigate to the project:

```bash
cd sales-performance-analytics
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit dashboard:

```bash
streamlit run app/app.py
```

The dashboard will open in your browser.

---

## 💡 Business Recommendations

Based on the analysis:

1. Review high-discount sales strategies.
2. Investigate the negative profitability of Tables and Bookcases.
3. Prioritize high-margin products such as Copiers, Phones, and Accessories.
4. Investigate the low profitability of the Central region.
5. Evaluate customers using both sales and profit.
6. Develop region- and product-specific pricing strategies.

---

## 🎯 Skills Demonstrated

This project demonstrates practical experience in:

- Exploratory Data Analysis (EDA)
- Data Cleaning
- Data Aggregation
- Business Analytics
- KPI Development
- Data Visualization
- Customer Analysis
- Profitability Analysis
- Discount Analysis
- Interactive Dashboard Development
- Python Data Analysis
- Streamlit Application Development

---

## 👩‍💻 Author

**Simge Altun**

Computer Engineering & Electrical-Electronics Engineering Student

GitHub: [GitHub Profile](https://github.com/Simsim010)