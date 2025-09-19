from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai
import os

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

app = FastAPI()

class PromptRequest(BaseModel):
    prompt: str

@app.get("/")
def root():
    return {"message": "Day 3 Agentic AI server is live!"}

@app.post("/generate")
def generate_text(data: PromptRequest):
    try:
        if not data.prompt.strip():
            raise HTTPException(status_code=400, detail="Prompt cannot be empty")
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(data.prompt)
        return {"prompt": data.prompt, "output": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
