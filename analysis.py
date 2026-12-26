
import pandas as pd

# Read medicine data
medicines = pd.read_csv("data/medicines.csv")

print("\n===== PHARMADATA INVENTORY =====")
print(medicines)

# 1. Total inventory
print("\n===== INVENTORY SUMMARY =====")
print("Total medicine records:", len(medicines))
print("Total stock quantity:", medicines["quantity"].sum())
print("Average medicine price:", round(medicines["price"].mean(), 2))

# 2. Low stock detection
print("\n===== LOW STOCK MEDICINES =====")

low_stock = medicines[medicines["quantity"] < 100]

if low_stock.empty:
    print("No low-stock medicines found.")
else:
    print(low_stock[["medicine_name", "quantity"]])

# 3. Expiry monitoring
print("\n===== EXPIRY MONITORING =====")

medicines["expiry_date"] = pd.to_datetime(medicines["expiry_date"])

today = pd.Timestamp.today().normalize()

expiring_soon = medicines[
    (medicines["expiry_date"] >= today) &
    (medicines["expiry_date"] <= today + pd.Timedelta(days=90))
]

if expiring_soon.empty:
    print("No medicines expiring within 90 days.")
else:
    print(expiring_soon[["medicine_name", "expiry_date"]])

# 4. Already expired medicines
print("\n===== EXPIRED MEDICINES =====")

expired = medicines[medicines["expiry_date"] < today]

if expired.empty:
    print("No expired medicines found.")
else:
    print(expired[["medicine_name", "expiry_date"]])

print("\n===== ANALYSIS COMPLETED =====")
