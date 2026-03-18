import requests
import os
import json
from dotenv import load_dotenv
from auth import get_access_token

load_dotenv()

BASE_URL = os.getenv("API_BASE_URL")
OUTPUT_FILE = "output/cases.json"


def fetch_cases(limit=5):
    token = get_access_token()
    if not token:
        print("Auth failed. Exiting.")
        return

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    # verify=False used locally due to corporate SSL proxy
    response = requests.get(f"{BASE_URL}?_limit={limit}", headers=headers, verify=False)

    if response.status_code != 200:
        print(f"Request failed. Status: {response.status_code}")
        return

    cases = response.json()

    # Save response locally
    os.makedirs("output", exist_ok=True)
    with open(OUTPUT_FILE, "w") as f:
        json.dump(cases, f, indent=2)

    print(f"Saved {len(cases)} cases to {OUTPUT_FILE}")
    return cases


if __name__ == "__main__":
    fetch_cases()