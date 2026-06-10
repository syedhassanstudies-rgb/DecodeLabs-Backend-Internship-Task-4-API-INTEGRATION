from groq import AsyncGroq
from dotenv import load_dotenv
import os

load_dotenv()

client = AsyncGroq(api_key=os.getenv("GROQ_API_KEY"))

async def get_ai_response(message: str) -> dict:
    completion = await client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": message
            }
        ],
        max_tokens=512
    )

    return {
        "message": completion.choices[0].message.content,
        "model": completion.model,
        "tokens_used": completion.usage.total_tokens
    }