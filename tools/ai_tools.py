tools = [
    {
        "type": "function",
        "function": {
            "name": "create_task",
            "description": "Создать новую задачу в канбан-доске",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string"},
                    "column": {"type": "string"},
                    "description": {"type": "string"}
                },
                "required": ["title", "column"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "move_task",
            "description": "Переместить задачу в другую колонку",
            "parameters": {
                "type": "object",
                "properties": {
                    "task_title": {"type": "string"},
                    "target_column": {"type": "string"}
                },
                "required": ["task_title", "target_column"]
            }
        }
    }
]