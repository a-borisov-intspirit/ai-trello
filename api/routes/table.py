from fastapi import APIRouter
from schemas.card import CardCreate
from services.task_service import create_task, move_task
from db.supabase import supabase

router = APIRouter()
# refactor: replace mocked ID
@router.get("/table")
def get_table_data():
    response = supabase.table("lists").select(
        "id, title, position, cards(id, title, description, position)"
    ).eq("board_id", "fd743a71-6c39-4760-b9bc-ddcc4de44e68").order("position").execute()
    return response.data
