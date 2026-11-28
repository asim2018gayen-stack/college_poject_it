import yfinance as yf
def get_stock_data(symbol):
    stock = yf.Ticker(symbol)
    data = stock.history(period="1d")
    if data.empty:
        print("Invalid stock symbol!")
        return
    current_price = data["Close"].iloc[-1]
    opening_price = data["Open"].iloc[-1]
    change = current_price - opening_price
    percentage = (change / opening_price) * 100
    print("\n- STOCK INFORMATION -")
    print("Stock:", symbol.upper())
    print("Current Price:", round(current_price, 2))
    print("Opening Price:", round(opening_price, 2))
    print("Change:", round(change, 2))
    print("Change %:", round(percentage, 2), "%")
symbol = input("Enter stock symbol: ")
get_stock_data(symbol)