import json
from fastapi import APIRouter
from services.ai_service import client
from tools.ai_tools import tools
from core.prompts import SYSTEM_PROMPT
from services.task_service import create_task, move_task

router = APIRouter()

@router.post("/chat")
async def chat(user_message: str):
    response = client.chat.completions.create(
        model="gpt-5.4",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ],
        tools=tools
    )

    msg = response.choices[0].message

    if not msg.tool_calls:
        return {"reply": msg.content}

    tool_messages = []
    results = []

    for call in msg.tool_calls:
        name = call.function.name
        args = json.loads(call.function.arguments)

        if name == "create_task":
            result = create_task(**args)

        elif name == "move_task":
            result = move_task(**args)

        else:
            result = {"error": "Unknown tool"}

        results.append(result)

        tool_messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": json.dumps(result)
        })

    second_response = client.chat.completions.create(
        model="gpt-5.4",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
            msg,
            *tool_messages
        ]
    )

    return {
        "reply": second_response.choices[0].message.content,
        "data": results
    }

