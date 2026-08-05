import pandas as pd

# Load the dataset
df = pd.read_csv("customer_churn.csv")

# Display the dataset
print("Customer Churn Dataset")
print(df)

# Total customers
total_customers = len(df)

# Customers who left
churned_customers = len(df[df["Churn"] == "Yes"])

# Customers who stayed
active_customers = len(df[df["Churn"] == "No"])

# Churn Rate
churn_rate = (churned_customers / total_customers) * 100

print("\n----- Customer Churn Analysis -----")
print("Total Customers :", total_customers)
print("Customers Left :", churned_customers)
print("Active Customers :", active_customers)
print("Churn Rate : {:.2f}%".format(churn_rate))

# Subscription-wise churn
print("\nSubscription-wise Churn")
print(df.groupby("Subscription")["Churn"].value_counts())

# Average Monthly Charges
print("\nAverage Monthly Charges")
print(df.groupby("Subscription")["MonthlyCharges"].mean())
import matplotlib.pyplot as plt

# Count churn values
churn_counts = df["Churn"].value_counts()

# Bar Chart
plt.figure(figsize=(6,4))
churn_counts.plot(kind="bar")
plt.title("Customer Churn Count")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")
plt.savefig("bar_chart.png")
plt.show()

# Pie Chart
plt.figure(figsize=(6,6))
churn_counts.plot(kind="pie", autopct="%1.1f%%")
plt.title("Customer Churn Distribution")
plt.ylabel("")
plt.savefig("pie_chart.png")
plt.show()