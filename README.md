# Server

Simple Python backend built with FastAPI for the Trello tool-calling project.

## Requirements

- Python 3.11+
- Supabase project and credentials
- OpenAI API key

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the `server` folder with:

```env
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
OPEN_AI_KEY=your_openai_api_key
```

## Run

Start the API with Uvicorn:

```bash
uvicorn main:app --reload
```

By default the server runs on `http://127.0.0.1:8000`.

## API Endpoints

- `POST /chat` - Send a message to the AI chat endpoint.
- `POST /cards` - Create a new card.
- `POST /cards/move` - Move a card to another list.
- `GET /table` - Get table data from Supabase.

## Notes

- The app loads environment variables from `.env` using `python-dotenv`.
- The main app is defined in `main.py`.
