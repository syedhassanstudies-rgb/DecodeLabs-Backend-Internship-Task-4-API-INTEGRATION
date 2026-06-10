# DecodeLabs Backend Development — Project 4

Industrial Training Kit — Batch 2026  
Built with **Python + FastAPI + Groq AI**

---

## Project Overview

**Third-Party API Integration** — Fetch and process data from an external AI API and serve it through your own endpoint.

| Requirement | Implementation |
|-------------|----------------|
| Securely store external API key | Groq key stored in `.env`, loaded via `python-dotenv` |
| Fetch external data asynchronously | `AsyncGroq` client with `async/await` |
| Reformat and serve to users | Clean JSON response with message, model, and token count |

---

## Tech Stack

- **FastAPI** — web framework
- **Groq** — AI inference API (Llama 3.1 8B)
- **python-dotenv** — environment variable management

---

## Project Structure

```
decodelabs-p4/
├── main.py        # FastAPI routes
├── ai.py          # Groq client and async AI logic
├── schemas.py     # Pydantic request/response models
├── .env           # GROQ_API_KEY (not committed)
└── requirements.txt
```

---

## Setup

**1. Clone and create virtual environment**
```bash
git clone <repo-url>
cd decodelabs-p4
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Create `.env` file**
```
GROQ_API_KEY=your_groq_api_key_here
```

**4. Run the server**
```bash
uvicorn main:app --reload
```

**5. Open API docs**
```
http://localhost:8000/docs
```

---

## API Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/` | Health check | No |
| POST | `/chat` | Send a message to the AI | No |

---

## Request / Response

**POST `/chat`**

Request:
```json
{
  "message": "What is a REST API in one sentence?"
}
```

Response:
```json
{
  "message": "A REST API is a set of rules...",
  "model": "llama-3.1-8b-instant",
  "tokens_used": 212
}
```

---

## How It Works

```
POST /chat  { "message": "..." }
      ↓
FastAPI receives request, validates via Pydantic
      ↓
AsyncGroq client sends request to Groq API (non-blocking)
      ↓
Response reformatted into clean JSON
      ↓
Returned to user with message + model + token count
```

**Why async?**  
External HTTP calls can take hundreds of milliseconds. Using `async/await` means the server doesn't freeze while waiting for Groq to respond — it handles other requests in the meantime.

---

## Generate requirements.txt

```bash
pip freeze > requirements.txt
```

---

## Notes

- `GROQ_API_KEY` must never be committed to version control
- Model used: `llama-3.1-8b-instant` (Groq free tier)
- `AsyncGroq` is used instead of `Groq` to enable non-blocking requests