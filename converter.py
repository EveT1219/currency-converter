import requests

current_currency = input("Please enter the currency you want to convert FROM (3 characters; ex. EUR, USD): ").upper()

target_currency = input("Please enter the currency you want to convert TO (3 characters; ex. EUR, USD): ").upper()
url = f"https://api.frankfurter.dev/v1/latest?base={current_currency}&symbols={target_currency}"

data = requests.get(url).json() # visit url, turn into dictionary
print(data)

if "rates" not in data:
    print("Invalid currency. Try again!")
    exit()

current_amount = input("Please enter amount you want to convert: ") # take amt to convert
current_amount = float(current_amount)

rate = data["rates"][target_currency]
result = current_amount * rate
result = round(result, 2)
print(f"{current_currency} {current_amount} is {target_currency} {result}")