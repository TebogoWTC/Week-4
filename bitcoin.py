import sys
import requests

def main():
    if len(sys.argv) != 2:
        print("Usage: python bitcoin.py <number_of_bitcoins>")
        sys.exit(1)

    try:
        n = float(sys.argv[1])
    except ValueError:
        print("Error: The argument must be a number.")
        sys.exit(1)

    api_key = "YourApiKey"  # Replace with your actual API key
    url = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={api_key}"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        bitcoin_price = float(data['data']['priceUsd'])
        total_cost = n * bitcoin_price
        print(f"The cost of {n:.4f} Bitcoins is: ${total_cost:,.4f}")
    except requests.RequestException:
        print("Error: Unable to fetch data from CoinCap API.")
        sys.exit(1)

if __name__ == "__main__":
    main()