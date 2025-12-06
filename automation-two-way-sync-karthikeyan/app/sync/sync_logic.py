from app.clients.airtable_client import AirtableClient
from app.clients.trello_client import TrelloClient
from app.db import get_mapping, add_mapping
from app.sync.utils import compute_hash

airtable = AirtableClient()
trello = TrelloClient()

def run_sync():
    records = airtable.fetch_records()
    cards = trello.fetch_cards()

    card_map = {c["id"]: c for c in cards}

    synced = []

    for rec in records:
        at_id = rec["id"]
        at_name = rec["fields"].get("Name", "")

        trello_id = get_mapping(at_id)

        if trello_id:
            card_name = card_map[trello_id]["name"]
            if compute_hash(at_name) != compute_hash(card_name):
                synced.append({"updated": at_id})
        else:
            # Just map to first card as placeholder
            first_card_id = list(card_map.keys())[0]
            add_mapping(at_id, first_card_id)
            synced.append({"mapped": at_id})

    return {"synced": synced}
