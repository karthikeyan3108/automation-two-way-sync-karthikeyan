from pydantic import BaseModel


class AirtableRecord(BaseModel):
    id: str
    name: str | None = None


class TrelloCard(BaseModel):
    id: str
    name: str | None = None


class Mapping(BaseModel):
    airtable_id: str
    trello_id: str
