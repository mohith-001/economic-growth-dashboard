import pandas as pd
import zipfile
import os

# --- Helper to extract and load CSV ---
def extract_and_load(zip_path):
    with zipfile.ZipFile(zip_path, 'r') as z:
        # find the first .csv file
        csv_name = [f for f in z.namelist() if f.endswith('.csv')][0]
        z.extract(csv_name)
        return pd.read_csv(csv_name, skiprows=4)

# --- Load datasets ---
print("Loading GDP growth data...")
gdp_df = extract_and_load("API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_130026.csv")

print("Loading Employment data...")
emp_df = extract_and_load("API_SL.EMP.TOTL.SP.ZS_DS2_en_csv_v2_123279.csv")

# --- Function to tidy each dataset ---
def tidy(df, value_name):
    df = df.rename(columns={"Country Name": "Country", "Country Code": "CountryCode"})
    years = [c for c in df.columns if c.isdigit()]
    df_long = df.melt(id_vars=["Country", "CountryCode"], value_vars=years,
                      var_name="Year", value_name=value_name)
    df_long["Year"] = df_long["Year"].astype(int)
    return df_long[["Country", "CountryCode", "Year", value_name]]

# --- Tidy both ---
gdp_tidy = tidy(gdp_df, "GDP_growth")
emp_tidy = tidy(emp_df, "Employment_rate")

# --- Merge both datasets ---
merged = pd.merge(gdp_tidy, emp_tidy, on=["Country", "CountryCode", "Year"], how="outer")

# --- Clean data ---
merged = merged.dropna(subset=["GDP_growth", "Employment_rate"], how="all")
merged = merged.sort_values(["Country", "Year"])

# --- Save cleaned data ---
output_file = "cleaned_econ_employ.csv"
merged.to_csv(output_file, index=False)
print(f"✅ Saved cleaned dataset as {output_file}")
print(merged.head())
