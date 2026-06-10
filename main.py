from fastapi import FastAPI, HTTPException
from ai import get_ai_response
import schemas

app = FastAPI()

@app.get("/")
def home():
    return {"message": "DecodeLabs P4 - API Integration"}

@app.post("/chat", response_model=schemas.ChatResponse)
async def chat(request: schemas.ChatRequest):
    try:
        response = await get_ai_response(request.message)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI API error: {str(e)}")
