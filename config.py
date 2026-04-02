"""
Configuration module for NASDAQ API authentication.
Loads the API key securely from environment variables.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Retrieve NASDAQ API key
NASDAQ_API_KEY = os.getenv("NASDAQ_API_KEY")

# Base URL for NASDAQ Data Link API
NASDAQ_BASE_URL = "https://data.nasdaq.com/api/v3"


def get_api_key():
    """
    Returns the NASDAQ API key.
    Raises an error if the key is not configured.
    """
    if not NASDAQ_API_KEY or NASDAQ_API_KEY == "your_api_key_here":
        print("ERROR: NASDAQ API key is not configured.")
        print("Please set your API key in the .env file:")
        print('  NASDAQ_API_KEY=your_actual_key_here')
        sys.exit(1)
    return NASDAQ_API_KEY


if __name__ == "__main__":
    # Quick verification when run directly
    key = get_api_key()
    masked = key[:4] + "*" * (len(key) - 8) + key[-4:]
    print(f"✅ API key loaded successfully: {masked}")
    print(f"📡 Base URL: {NASDAQ_BASE_URL}")
