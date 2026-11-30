
# CodeAlpha Internship - Task 2
# Stock Portfolio Tracker

import csv

# Predefined stock prices
stock_prices = {
    "AAPL": 230.00,
    "TSLA": 350.00,
    "GOOGL": 180.00,
    "MSFT": 420.00,
    "AMZN": 220.00,
    "NVDA": 140.00,
    "META": 600.00
}

# User portfolio
portfolio = {}


def show_stocks():
    print("\n--- Available Stocks ---")
    for stock, price in stock_prices.items():
        print(f"{stock}: ${price:.2f}")


def add_stock():
    stock = input("Enter stock symbol: ").upper()

    if stock not in stock_prices:
        print("Invalid stock symbol!")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        portfolio[stock] = portfolio.get(stock, 0) + quantity
        print(f"{quantity} shares of {stock} added successfully!")

    except ValueError:
        print("Please enter a valid integer quantity.")


def view_portfolio():
    if not portfolio:
        print("\nYour portfolio is empty.")
        return

    print("\n--- Your Portfolio ---")
    print(f"{'Stock':<10}{'Quantity':<10}{'Price':<15}{'Value':<15}")

    total = 0

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity
        total += value

        print(f"{stock:<10}{quantity:<10}${price:<14.2f}${value:<14.2f}")

    print("-" * 50)
    print(f"Total Investment: ${total:.2f}")


def save_portfolio():
    if not portfolio:
        print("Your portfolio is empty. Nothing to save.")
        return

    with open("portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Stock", "Quantity", "Price", "Total Value"])

        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            value = price * quantity
            writer.writerow([stock, quantity, price, value])

        total = sum(
            stock_prices[stock] * quantity
            for stock, quantity in portfolio.items()
        )

        writer.writerow([])
        writer.writerow(["Total Investment", "", "", total])

    print("Portfolio saved to portfolio.csv successfully!")


def main():
    while True:
        print("\n===== STOCK PORTFOLIO TRACKER =====")
        print("1. Show available stocks")
        print("2. Add stock")
        print("3. View portfolio")
        print("4. Save portfolio")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            show_stocks()

        elif choice == "2":
            add_stock()

        elif choice == "3":
            view_portfolio()

        elif choice == "4":
            save_portfolio()

        elif choice == "5":
            print("Thank you for using Stock Portfolio Tracker!")
            break

        else:
            print("Invalid choice. Please choose between 1 and 5.")


if __name__ == "__main__":
    main()
