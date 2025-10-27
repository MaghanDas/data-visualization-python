
import pandas as pd 
import matplotlib.pyplot as plt

# load dataset 
df = pd.read_csv("data/weather_data.csv")

# display the dataset...
# print("Weather Data:\n", df.head())

# basic info about the dataset ... 
# print("\nDataFrame Info: ")
# print(df.info())

# checking missing values.
# print("Missing values: ", df.isnull().sum())
# Handle missing data (if any)
df.fillna(0, inplace=True)

# convert Date to datetime format..
df["Date"] = pd.to_datetime(df["Date"])

# Ensure numeric columns are numeric
df["Rainfall_mm"] = pd.to_numeric(df["Rainfall_mm"], errors="coerce")
df["Temperature_C"] = pd.to_numeric(df["Temperature_C"], errors="coerce")

# compute basic statistics 
print("\nAverage Rainfall: ", df["Rainfall_mm"].mean())
print("Average Temperature: ", df["Temperature_C"].mean())
print("Maximum Temperature: ", df["Temperature_C"].max())
print("days with no rain: ", (df["Rainfall_mm"]==0).sum())


# .fillna() replaces missing data
# .to_datetime() converts date strings into date objects
# .to_numeric() ensures proper numeric types
# .mean(), .max(), and filtering expressions help summarize data


summary = {
    "Average Rainfall (mm)": [df["Rainfall_mm"].mean()],
    "Average Temperature (°C)": [df["Temperature_C"].mean()],
    "Max Temperature (°C)": [df["Temperature_C"].max()],
    "Days Without Rain": [(df["Rainfall_mm"] == 0).sum()]
}

summary_df = pd.DataFrame(summary)
summary_df.to_csv("data/summary.csv", index=False)
print("\nSummary saved as data/summary.csv")




