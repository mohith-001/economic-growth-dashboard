# Economic Growth vs Employment Interactive Dashboard
🎯 Project Title

Economic Growth vs Employment — Interactive Dashboard

🧩 Overview

This project explores the relationship between GDP growth and employment rates across countries using data from the World Bank.
It supports Sustainable Development Goal 8 (SDG 8): Decent Work & Economic Growth, focusing on how economic performance influences job opportunities.

The final deliverable includes:

A cleaned dataset (cleaned_econ_employ.csv)

Exploratory data analysis (EDA) with visual insights

A simple regression model for correlation

An interactive dashboard built using Streamlit

🧠 Objectives

Analyze the correlation between GDP growth and employment rates.

Visualize global and country-level trends over time.

Provide an easy-to-use dashboard for exploring the data interactively.

📂 Project Structure
EconomicGrowth_Project/
│
├── API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_130026.zip   # GDP growth data
├── API_SL.EMP.TOTL.SP.ZS_DS2_en_csv_v2_123279.zip   # Employment data
│
├── cleaned_econ_employ.csv                          # Final cleaned dataset
│
├── clean_and_merge.py                               # Data cleaning + merge script
├── eda.py                                           # Exploratory data analysis (Matplotlib/Seaborn)
├── app.py                                           # Streamlit interactive dashboard
│
├── README.md                                        # Project documentation
└── requirements.txt                                 # List of dependencies

⚙️ Setup Instructions
1. Create & activate virtual environment
python -m venv venv
# Activate
venv\Scripts\activate        # (Windows)
# or
source venv/bin/activate     # (Mac/Linux)

2. Install dependencies
pip install -r requirements.txt


Or manually:

pip install pandas numpy matplotlib seaborn plotly streamlit statsmodels openpyxl

3. Run data cleaning

Unzip the datasets and then run:

python clean_and_merge.py


This will generate cleaned_econ_employ.csv.

4. Perform EDA
python eda.py


This shows scatter plots, trends, and correlation heatmaps.

5. Launch Dashboard
streamlit run app.py


Then open the URL (usually http://localhost:8501) in your browser.

📊 Data Sources

All datasets are from the World Bank Data API:

GDP growth (annual %) — Indicator: NY.GDP.MKTP.KD.ZG

Employment to population ratio, 15+, total (%) — Indicator: SL.EMP.TOTL.SP.ZS

Data Period: 1991–2023 (varies by country)

🔍 Key Insights

GDP growth and employment generally move in the same direction, but the correlation varies across countries and years.

Economic crises (e.g., 2008, 2020) show noticeable drops in both GDP growth and employment.

Developing countries often exhibit more volatility compared to developed economies.

📈 Dashboard Features

Interactive scatter plot: GDP growth vs Employment rate

Year range slider for temporal analysis

Country multi-select dropdown

Animated view of changes over time

Option to view raw data table

📘 Methods Summary

Data Cleaning: Converted wide World Bank format to tidy long format using pandas.melt.

Analysis: Descriptive statistics, correlation, linear regression (statsmodels).

Visualization:

Static: Matplotlib & Seaborn

Interactive: Plotly + Streamlit

Reporting: Dashboard + short written summary.

📎 Requirements

Create a file named requirements.txt (optional but good practice):

pandas
numpy
matplotlib
seaborn
plotly
streamlit
statsmodels
openpyxl

🧩 Limitations

Analysis is descriptive (correlation ≠ causation).

Missing values for some countries/years reduce sample size.

No control for other macroeconomic variables (inflation, labor participation, etc.).

🏁 Future Improvements

Include regional comparisons (e.g., Asia vs Europe).

Add unemployment rate indicator.

Perform time-series modeling (ARIMA or regression).

Deploy dashboard online via Streamlit Cloud.

👨‍💻 Author

Name: Mohith raj and kishoraa 
Course: Mini Project – SDG 8: Decent Work & Economic Growth
