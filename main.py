import csv
import os
from datetime import date
FILE="expenses.csv"
FIELDS=["date","category","amount","note"]
def setup():
    if not os.path.exists(FILE):
        with open(FILE,"w",newline="",encoding="utf-8") as f:
            csv.writer(f).writerow(FIELDS)
def load():
    with open(FILE,newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))
def add_expense():
    category=input("Category (food, travel, bills...): ").strip().title()
    try:
        amount=float(input("Amount: "))
    except ValueError:
        print("Invalid amount.")
        return
    note=input("Note (optional): ").strip()
    day=input("Date (YYYY-MM-DD, Enter for today): ").strip() or str(date.today())
    with open(FILE,"a",newline="",encoding="utf-8") as f:
        csv.writer(f).writerow([day,category,f"{amount:.2f}",note])
    print("Expense saved.")
def view_all():
    rows=load()
    if not rows:
        print("No expenses yet.")
        return
    print(f"\n{'Date':<12}{'Category':<15}{'Amount':>10}  Note")
    for r in rows:
        print(f"{r['date']:<12}{r['category']:<15}{float(r['amount']):>10.2f}  {r['note']}")
def summary():
    rows=load()
    if not rows:
        print("No expenses yet.")
        return
    totals={}
    for r in rows:
        totals[r["category"]]=totals.get(r["category"],0)+float(r["amount"])
    print("\nCategory totals:")
    for cat,amt in sorted(totals.items(),key=lambda x:x[1],reverse=True):
        print(f"  {cat:<15}{amt:>10.2f}")
    print(f"\nGrand total: {sum(totals.values()):.2f}")
def monthly():
    month=input("Month (YYYY-MM): ").strip()
    total=sum(float(r["amount"]) for r in load() if r["date"].startswith(month))
    print(f"Total for {month}: {total:.2f}")
def main():
    setup()
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add expense\n2. View all\n3. Category summary\n4. Monthly total\n5. Exit")
        choice=input("Choose: ").strip()
        if choice=="1":
            add_expense()
        elif choice=="2":
            view_all()
        elif choice=="3":
            summary()
        elif choice=="4":
            monthly()
        elif choice=="5":
            print("Saved. Bye!")
            break
        else:
            print("Invalid option.")
main()
