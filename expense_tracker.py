import os
import csv

FILE = "expenses.csv"

def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    file_exists = os.path.exists(FILE)

    with open(FILE, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Name", "Amount"])

        writer.writerow([name, amount])

    print("Expense added successfully")

def view_expenses():
    if not os.path.exists(FILE):
     print("No expenses found.")
     return
    with open(FILE,"r") as file:
       reader = csv.reader(file)

       for row in reader:
           print(row)

def show_total():
    if not os.path.exists(FILE):
     print("No expense found")
     return
    total = 0

    with open(FILE,"r",newline="") as file:
     reader = csv.DictReader(file)

     for row in reader:
         total += float(row["Amount"])
    print("Total expenses:", total)

while True:
      print("n--- Personal Expense Tracker ---")
      print("1 Add Expense ")
      print("2 View Expenses ")
      print("3 Show Total ")
      print("4 Exit")

      choice = input("Enter your choice (1-4): ")

      if choice =="1":
          add_expense()
      elif choice =="2":
          view_expenses()
      elif choice =="3":
          show_total()
      elif choice =="4":
          print("Exiting...Goodbye!")
          break
      else:
          print("Invalid choice.Please enter a no. between 1 and 4.")