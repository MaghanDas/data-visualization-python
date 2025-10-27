
import pandas as pd 
import matplotlib.pyplot as plt 

# load the dataSet 

# Load the dataset
df = pd.read_csv("data/weather_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Line plot for Rainfall
plt.figure(figsize=(8,4))
plt.plot(df["Date"], df["Rainfall_mm"], marker='o', label="Rainfall (mm)")
plt.title("Daily Rainfall Trend in Budapest")
plt.xlabel("Date")
plt.ylabel("Rainfall (mm)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()



# Bar chart for Temperature
plt.figure(figsize=(8,4))
plt.bar(df["Date"].dt.strftime('%b %d'), df["Temperature_C"], color='orange')
plt.title("Temperature Variation in Budapest")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.tight_layout()
plt.show()


# 🧠 Concept:
# plt.plot() → line chart (good for trends)
# plt.bar() → bar chart (good for comparisons)
# tight_layout() → fixes overlapping labels