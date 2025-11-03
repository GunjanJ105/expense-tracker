import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os

# File to store expenses
FILE_NAME = "expenses.csv"

# Columns for our CSV
COLUMNS = ["Date", "Category", "Amount", "Description"]

# ✅ Step 1: Initialize CSV if not exists
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=COLUMNS)
    df.to_csv(FILE_NAME, index=False)

# ✅ Step 2: Function to add a new expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD) [Leave blank for today]: ").strip()
    if not date:
        date = datetime.today().strftime('%Y-%m-%d')

    category = input("Enter category (Food, Transport, Shopping, etc.): ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    new_expense = pd.DataFrame([[date, category, amount, description]], columns=COLUMNS)
    df = pd.read_csv(FILE_NAME)
    df = pd.concat([df, new_expense], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)
    print("✅ Expense added successfully!\n")

# ✅ Step 3: Function to view all expenses
def view_expenses():
    df = pd.read_csv(FILE_NAME)
    if df.empty:
        print("No expenses found.")
    else:
        print("\n💰 All Expenses:\n")
        print(df)

# ✅ Step 4: Function to analyze total spending by category
def analyze_expenses():
    df = pd.read_csv(FILE_NAME)
    if df.empty:
        print("No data to analyze.")
        return

    print("\n📊 Spending by Category:\n")
    category_summary = df.groupby("Category")["Amount"].sum()
    print(category_summary)

    # Optional: visualize with a bar chart
    category_summary.plot(kind='bar', color='skyblue')
    plt.title("Expense by Category")
    plt.ylabel("Amount (₹)")
    plt.show()

# ✅ Step 5: Function to show total expenses per month
def monthly_expenses():
    df = pd.read_csv(FILE_NAME)
    if df.empty:
        print("No data to analyze.")
        return

    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.to_period("M")
    monthly_summary = df.groupby("Month")["Amount"].sum()

    print("\n🗓️ Total Spending by Month:\n")
    print(monthly_summary)

    monthly_summary.plot(kind='line', marker='o', color='orange')
    plt.title("Monthly Expense Trend")
    plt.ylabel("Amount (₹)")
    plt.show()

# ✅ Step 6: Main menu loop
def main():
    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Analyze by Category")
        print("4. Monthly Expense Trend")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            analyze_expenses()
        elif choice == '4':
            monthly_expenses()
        elif choice == '5':
            print("👋 Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main()
