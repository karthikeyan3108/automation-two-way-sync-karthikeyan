import requests
from app.config import settings

class AirtableClient:
    def __init__(self):
        self.api_key = settings.AIRTABLE_API_KEY
        self.base_id = settings.AIRTABLE_BASE_ID
        self.table = settings.AIRTABLE_TABLE_NAME

        self.url = f"https://api.airtable.com/v0/{self.base_id}/{self.table}"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def fetch_records(self):
        r = requests.get(self.url, headers=self.headers)
        r.raise_for_status()
        return r.json().get("records", [])
