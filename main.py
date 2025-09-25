from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextRequest(BaseModel):
    text: str

@app.post("/improve")
async def improve_text(request: TextRequest):
    try:
        payload = {
            "text": request.text,
            "language": "en-US"
        }
        response = requests.post("https://api.languagetoolplus.com/v2/check", data=payload)
        result = response.json()

        # Apply corrections
        text = request.text
        for match in reversed(result.get("matches", [])):
            start = match["offset"]
            end = start + match["length"]
            replacement = match["replacements"][0]["value"] if match["replacements"] else text[start:end]
            text = text[:start] + replacement + text[end:]

        return {"improved_text": text}

    except Exception as e:
        return {"error": str(e)}
