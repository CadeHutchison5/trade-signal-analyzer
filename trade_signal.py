# -- FUNCTION 1: PRICE BEHAVIOR--

def analyze_breakdown(prices, support):
    count = 0
    last_price = None

    for p in prices:
        if p >= support:
            count += 1
            last_price = p
        if p < support:
            return (last_price, count)

    return (last_price, count)


# -- FUNCTION 2: PRICE SIGNAL --

def get_signal(last_price, count, total_amount_prices):

    if last_price is None:
        return "Immediate breakdown"

    elif count < total_amount_prices:
        if count >= 3:
            return "Strong support"
        else:
            return "Weak support"

    else:
        if count >= 3:
            return "Holding support"
        else:
            return "Low activity"


# --- HELPER FUNCTION ---

def run_analysis(prices, support):
    last_price, count = analyze_breakdown(prices, support)
    signal = get_signal(last_price, count, len(prices))
    return signal


# --- NEW HELPER FUNCTION ---

def display_stock(stock_name, prices, support):
    signal = run_analysis(prices, support)
    print(stock_name)
    print("Signal:", signal)


# --- DATA ---
stock_A = "Stock A"
support = 100
prices_A = [120, 115, 110, 95, 100]

stock_B = "Stock B"
prices_B = [90, 85, 80, 75, 70]
support_B = 80


display_stock(stock_A, prices_A, support)
print()
display_stock(stock_B, prices_B, support_B)
