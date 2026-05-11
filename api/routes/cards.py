from fastapi import APIRouter
from schemas.card import CardCreate
from services.task_service import create_task, move_task
from db.supabase import supabase

router = APIRouter()

@router.post("/cards")
def create_card(payload: CardCreate):
    response = supabase.rpc("create_card", {
        "p_list_id": payload.list_id,
        "p_title": payload.title,
        "p_description": payload.description
    }).execute()

    if response.data is None:
        return {"error": str(response)}

    return response.data

@router.post("/cards/move")
def move_card(card_id: str, new_list_id: str):
    res = supabase.rpc("move_card_to_end", {
        "p_card_id": card_id,
        "p_new_list_id": new_list_id
    }).execute()

    return res.data