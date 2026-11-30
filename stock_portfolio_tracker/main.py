import csv
import os

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 170,
    "AMZN": 200
}

portfolio = {}

def load_portfolio():
    global portfolio

    if os.path.exists("portfolio.csv"):
        with open("portfolio.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                stock = row["Stock"].upper()
                quantity = int(row["Quantity"])

                if stock in stock_prices and quantity > 0:
                    portfolio[stock] = quantity

    print("Portfolio data loaded successfully.")


def save_portfolio():
    with open("portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Stock", "Quantity"])

        for stock, quantity in portfolio.items():
            writer.writerow([stock, quantity])

    print("Portfolio saved successfully.")

def display_stocks():
    print("\n===== AVAILABLE STOCKS =====")

    for stock, price in stock_prices.items():
        print(f"{stock} : ₹{price}")

def add_stock():
    display_stocks()

    stock = input("\nEnter stock symbol: ").upper()

    if stock not in stock_prices:
        print("Invalid stock symbol.")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return

    except ValueError:
        print("Please enter a valid quantity.")
        return

    if stock in portfolio:
        portfolio[stock] += quantity
    else:
        portfolio[stock] = quantity

    print(f"{quantity} shares of {stock} added successfully.")

    save_portfolio()

def view_portfolio():
    print("\n===== YOUR PORTFOLIO =====")

    if not portfolio:
        print("Your portfolio is empty.")
        return

    print(f"{'Stock':<10}{'Price':<15}{'Quantity':<15}{'Value':<15}")
    print("-" * 55)

    total_investment = 0

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        investment = price * quantity

        total_investment += investment

        print(f"{stock:<10}₹{price:<14}{quantity:<15}₹{investment:<15}")

    print("-" * 55)
    print(f"Total Investment: ₹{total_investment:.2f}")


def remove_stock():
    if not portfolio:
        print("\nYour portfolio is empty.")
        return

    view_portfolio()

    stock = input("\nEnter stock symbol to remove: ").upper()

    if stock not in portfolio:
        print("Stock not found in your portfolio.")
        return

    try:
        quantity = int(input("Enter quantity to remove: "))

        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return

        if quantity > portfolio[stock]:
            print("You cannot remove more shares than you own.")
            return

    except ValueError:
        print("Please enter a valid quantity.")
        return

    portfolio[stock] -= quantity

    if portfolio[stock] == 0:
        del portfolio[stock]
        print(f"{stock} removed completely from portfolio.")

    else:
        print(f"{quantity} shares of {stock} removed successfully.")

    save_portfolio()


def main():

    load_portfolio()

    while True:

        print("\n===== STOCK PORTFOLIO TRACKER =====")
        print("1. Add Stock")
        print("2. View Portfolio")
        print("3. Remove Stock")
        print("4. Save Portfolio")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_stock()

        elif choice == "2":
            view_portfolio()

        elif choice == "3":
            remove_stock()

        elif choice == "4":
            save_portfolio()

        elif choice == "5":
            save_portfolio()
            print("Exiting Stock Portfolio Tracker.")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


if __name__ == "__main__":
    main()
