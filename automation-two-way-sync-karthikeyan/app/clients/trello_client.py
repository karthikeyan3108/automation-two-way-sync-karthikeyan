import requests
from app.config import settings

class TrelloClient:
    def __init__(self):
        self.key = settings.TRELLO_KEY
        self.token = settings.TRELLO_TOKEN
        self.board_id = settings.TRELLO_BOARD_ID
        self.base = "https://api.trello.com/1"

    def fetch_cards(self):
        url = f"{self.base}/boards/{self.board_id}/cards"
        params = {"key": self.key, "token": self.token}
        r = requests.get(url, params=params)
        r.raise_for_status()
        return r.json()
