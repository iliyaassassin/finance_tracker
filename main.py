import csv
import os

DATA_FILE = os.path.join("data", "transcations.csv") 

def main():
    while True:
        print("debug")
        show_menu()
        choice = input("Enter your choice (1-6):")
        if choice == "1":
            add_transaction()
        elif choice == "2":
            view_transaction()
        elif choice == "3":
            show_summary()
        elif choice == "5":
            save_report()
        elif choice == "6":
            print("See you soon!")
            break
        else:
            print("Invalid choice: please try again.")


def show_menu():
    """Display the main menu."""
    print("\n===== Personal Finance Tracker =====")
    print("1. Add a transaction")
    print("2. View all transaction")
    print("3. sho_summer")
    print("5. save_report")
    print("6. Exit")



def add_transaction():
    """Get transaction details from user and save to file.""" 
    t_type = input("Type (income/expense): ").strip().lower()  
    if t_type not in ("income", "expense"):
        print("Invalid type. Please enter 'income' or 'expense'.")
        return

    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Category (e.g., food, salary, transport): ").strip()
    date = input("Date (YYYY-MM-DD): ").strip()

    transaction = {
        "type" : t_type,
        "amount" : amount,
        "category" : category,
        "date" : date
    }

    save_transaction(transaction)
    print("Transaction saved successfully!")

def save_transaction(transaction):
    """Append a transaction to the csv file."""
    file_exists = os.path.isfile(DATA_FILE)

    with open(DATA_FILE, mode="a", newline=" ", encoding="UTF-8") as fhand:
        writer = csv.writer(fhand)
        if not file_exists:
            writer.writerow(["type", "amount", "category", "date"])
        writer.writerow([
            transaction["type"],
            transaction["amount"],
            transaction["category"],
            transaction["date"]
        ])



def view_transaction():
    """Read and display all transactions from the csv file"""
    if not os.path.isfile(DATA_FILE):
        print("no transactions found. Add one first")
        return
    
    with open(DATA_FILE, mode="r", encoding="UTF-8") as fhand:
        reader = csv.reader(fhand)
        header = next(reader)
        rows = list(reader)
        
    if not rows:
            print("no transactions to show")
            reader
    
    print("\n",f"{'-----All Transactions-----':^16}")
    print(f"{"Type":^15} {"Amount":^15} {"Category":^15} {"Data":^15}")
    print("." * 64)
    for row in rows:
        print(f"{row[0]:^15} {row[1]:^15} {row[2]:^15} {row[3]:^15}")
        
def loed_transactions():
    """Load all transactions from the csv file as a list of dictionaries"""
    if not os.path.isfile(DATA_FILE):
        return        
        
    transactions = []
    with open(DATA_FILE, mode="r", encoding="UTF-8") as fhand:
        reader = csv.DictReader(fhand)
        for row in reader:
            row["amount"] = float(row["amount"])
            transactions.append(row)
    return transactions

def show_summary():
    """Display total income and total expense."""
    transactions = loed_transactions()
    if not transactions:
        print("no transactions to summerize.")
        return
    
    total_incom = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expene = sum(t["amount"] for t in transactions if t["type"] == "expene")
    
    print("\n===== Financial summery =====")
    print(f"Total income = {total_expene:.2f}")
    print(f"Total Expense = {total_incom:.2f}")

def save_report():
    transactions = loed_transactions()
    print(transactions)
    if not transactions:
        print("no transactions to report")
        return
    
    REPORT_FILE = os.path.join("data", "report.text")
    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expene = sum(t["amount"] for t in transactions if t["type"] == "expene")
    with open(REPORT_FILE, "w", encoding="UTF-8") as fhand:
        fhand.write("=====finance report", "\n")
        fhand.write(f"Total income = {total_income:.2f}")
        fhand.write(f"Total expene = {total_expene:.2f}")
        fhand.write(f"net balanee = {total_income, total_expene:.2f}\n")
        fhand.write(f"{"Type":^15} {"Amount":^15} {"Category":^15} {"Data":^15}")
        fhand.write("-" * 64)

    for t in transactions:
        fhand.write(f"{"Type":^15} {"Amount":^15} {"Category":^15} {"Data":^15}")
        
        
    
    
    
    

    
       
    
if __name__ == "__main__":
    main()