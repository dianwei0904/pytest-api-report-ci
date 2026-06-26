import os

import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
REQRES_API_KEY = os.getenv("REQRES_API_KEY")


class APIClient:

    def __init__(self):
        if not BASE_URL:
            raise ValueError("BASE_URL is not set in .env")

        if not REQRES_API_KEY:
            raise ValueError("REQRES_API_KEY is not set in .env")

        self.base_url = BASE_URL
        self.headers = {
            "x-api-key": REQRES_API_KEY
        }

    def get(self, endpoint):
        return requests.get(
            f"{self.base_url}{endpoint}",
            headers=self.headers,
            timeout=10
        )