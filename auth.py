import requests
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("API_BASE_URL")


def get_access_token():
    # Quick connectivity check before proceeding
    response = requests.get(BASE_URL, verify=False)

    if response.status_code == 200:
        return "poc-token"
    
    print(f"Could not reach API. Status: {response.status_code}")
    return None