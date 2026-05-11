from db.supabase import supabase

def get_column_id_by_title(title: str):
    res = supabase.table("lists") \
        .select("id") \
        .eq("title", title) \
        .single() \
        .execute()

    if not res.data:
        raise ValueError(f"Column '{title}' not found")

    return res.data["id"]

def get_task_id_by_title(title: str):
    res = supabase.table("cards") \
        .select("id") \
        .eq("title", title) \
        .single() \
        .execute()

    if not res.data:
        raise ValueError(f"Task '{title}' not found")

    return res.data["id"]
def create_task(title, column, description=None):
    res = supabase.table("lists") \
        .select("id") \
        .eq("title", column) \
        .single() \
        .execute()

    response = supabase.rpc("create_card", {
        "p_list_id": res.data["id"],
        "p_title": title,
        "p_description": description
    }).execute()
    return {
        "status": "created",
        "title": title,
        "column": column
    }

def move_task(task_title, target_column):
    task_id = get_task_id_by_title(task_title)
    list_id = get_column_id_by_title(target_column)
    
    res = supabase.rpc("move_card_to_end", {
        "p_card_id": task_id,
        "p_new_list_id": list_id
    }).execute()
    return {
        "status": "moved",
        "task_title": task_title,
        "column": target_column
    }