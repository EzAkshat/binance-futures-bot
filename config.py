import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

def get_api_client(testnet=True):
    """Return a configured Binance Futures API client."""
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    if not api_key or not api_secret:
        raise ValueError("API key or secret not set in .env")
    client = Client(api_key, api_secret)
    if testnet:
        client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
        client.FUTURES_DATA_URL = 'https://testnet.binancefuture.com/fdata'
    return client