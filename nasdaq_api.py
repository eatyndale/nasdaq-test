"""
NASDAQ Data Link API - Request Construction & Data Fetching
Constructs authenticated requests with dataset code, date range, and API key.
"""

import requests
import pandas as pd
from config import get_api_key, NASDAQ_BASE_URL


def fetch_dataset(
    dataset_code,
    database_code="WIKI",
    start_date=None,
    end_date=None,
    order="asc",
    collapse=None,
    limit=None,
):
    """
    Construct and send a request to the NASDAQ Data Link API.

    Parameters
    ----------
    dataset_code : str
        The dataset code (e.g., "AAPL" for Apple, "MSFT" for Microsoft).
    database_code : str
        The database code (default: "WIKI" for Wiki EOD Stock Prices).
    start_date : str, optional
        Start date in "YYYY-MM-DD" format.
    end_date : str, optional
        End date in "YYYY-MM-DD" format.
    order : str, optional
        Sort order — "asc" (oldest first) or "desc" (newest first).
    collapse : str, optional
        Frequency collapse — "daily", "weekly", "monthly", "quarterly", "annual".
    limit : int, optional
        Maximum number of rows to return.

    Returns
    -------
    pd.DataFrame
        DataFrame containing the requested financial data.
    """

    # --- Build the endpoint URL ---
    url = f"{NASDAQ_BASE_URL}/datasets/{database_code}/{dataset_code}.json"

    # --- Construct query parameters ---
    params = {
        "api_key": get_api_key(),
    }

    if start_date:
        params["start_date"] = start_date
    if end_date:
        params["end_date"] = end_date
    if order:
        params["order"] = order
    if collapse:
        params["collapse"] = collapse
    if limit:
        params["limit"] = limit

    # --- Display request details ---
    print(f"📡 Requesting data from NASDAQ Data Link API")
    print(f"   Database:   {database_code}")
    print(f"   Dataset:    {dataset_code}")
    print(f"   Date range: {start_date or 'earliest'} → {end_date or 'latest'}")
    print(f"   URL:        {url}")
    print()

    # --- Send the request ---
    response = requests.get(url, params=params)

    # --- Handle the response ---
    if response.status_code != 200:
        print(f"❌ Request failed with status code {response.status_code}")
        print(f"   Response: {response.text}")
        return None

    data = response.json()

    # --- Parse into DataFrame ---
    dataset = data.get("dataset", {})
    column_names = dataset.get("column_names", [])
    rows = dataset.get("data", [])

    if not rows:
        print("⚠️  No data returned for the given parameters.")
        return None

    df = pd.DataFrame(rows, columns=column_names)

    # Convert 'Date' column to datetime if present
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])

    print(f"✅ Successfully fetched {len(df)} rows")
    print(f"   Columns: {', '.join(column_names)}")
    print(f"   Dataset: {dataset.get('name', 'N/A')}")
    print()

    return df


# --- Run directly to test ---
if __name__ == "__main__":
    # Example: Fetch Apple stock data for 2023
    df = fetch_dataset(
        dataset_code="AAPL",
        database_code="WIKI",
        start_date="2023-01-01",
        end_date="2023-12-31",
    )

    if df is not None:
        print("── First 5 rows ──")
        print(df.head().to_string(index=False))
        print()
        print("── Summary Statistics ──")
        print(df.describe().to_string())
