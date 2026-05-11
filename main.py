from fastapi import FastAPI
from api.routes import chat, cards, table

app = FastAPI()

app.include_router(chat.router)
app.include_router(cards.router)
app.include_router(table.router)

