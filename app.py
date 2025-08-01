
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
file_path = "consumption_final.csv"  # Path to uploaded dataset
df = pd.read_csv(file_path)

# Convert Timestamp column to datetime format
df["Timestamp"] = pd.to_datetime(df["Timestamp"])

# Convert numerical columns to proper format
df["Energy_Consumption (kWh)"] = pd.to_numeric(df["Energy_Consumption (kWh)"], errors='coerce')
df["Cost ($)"] = pd.to_numeric(df["Cost ($)"], errors='coerce')

# Calculate total energy used and total cost
total_energy = df["Energy_Consumption (kWh)"].sum()
total_cost = df["Cost ($)"].sum()

# Streamlit dashboard
st.title("🔋 Energy Consumption Dashboard")
st.sidebar.header("📊 Filters & Settings")

# Display total energy used and total cost
st.markdown(f"### 📌 **Total Energy Used:** {total_energy:.2f} kWh")
st.markdown(f"### 💰 **Total Cost:** ${total_cost:.2f}")

# Plot Energy Consumption Trend
st.subheader("📈 Energy Consumption Over Time")
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(df["Timestamp"], df["Energy_Consumption (kWh)"], marker="o", linestyle="-", color="blue")
ax.set_xlabel("Time")
ax.set_ylabel("Energy Consumption (kWh)")
ax.set_title("Energy Usage Trend")
plt.xticks(rotation=45)
st.pyplot(fig)

# Plot Cost Trend
st.subheader("💰 Cost Trend Over Time")
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(df["Timestamp"], df["Cost ($)"], marker="s", linestyle="-", color="green")
ax.set_xlabel("Time")
ax.set_ylabel("Cost ($)")
ax.set_title("Cost Trend")
plt.xticks(rotation=45)
st.pyplot(fig)

# Energy Usage by Warning Level
st.subheader("⚠ Energy Consumption Warnings")
if "Warning" in df.columns:
    warning_counts = df["Warning"].value_counts()
    st.bar_chart(warning_counts)

# Energy Reduction Suggestions
st.subheader("💡 Tips to Reduce Energy Consumption")
st.markdown("""
- **Use energy-efficient appliances**
- **Turn off unused devices**
- **Optimize HVAC settings** (e.g., set thermostat to optimal temperature)
- **Improve insulation** to reduce heating/cooling costs
- **Use smart power strips** to prevent energy waste
- **Schedule energy-intensive tasks** during off-peak hours
- **Switch to LED lighting** for lower consumption
""")

# Allow user to select a date range
st.sidebar.subheader("📅 Select Date Range")
start_date = st.sidebar.date_input("Start Date", df["Timestamp"].min().date())
end_date = st.sidebar.date_input("End Date", df["Timestamp"].max().date())

# Filter data based on user selection
df_filtered = df[(df["Timestamp"] >= str(start_date)) & (df["Timestamp"] <= str(end_date))]

# Display filtered total energy and cost
filtered_energy = df_filtered["Energy_Consumption (kWh)"].sum()
filtered_cost = df_filtered["Cost ($)"].sum()

st.sidebar.write(f"📊 **Filtered Energy Consumption:** {filtered_energy:.2f} kWh")
st.sidebar.write(f"💰 **Filtered Cost:** ${filtered_cost:.2f}")

# Show data preview
st.subheader("📋 Raw Data Preview")
st.dataframe(df_filtered)
