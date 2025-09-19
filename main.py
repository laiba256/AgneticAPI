import os
from dotenv import load_dotenv
import google.generativeai as genai
from fastapi import FastAPI
from pydantic import BaseModel
from gemini_api import analyze_component

app = FastAPI()

class ComponentRequest(BaseModel):
    name: str
@app.get("/")
def read_root():
    return {"message": "FastAPI server is running!"}

#to analyze components
@app.post("/analyze")
def analyze(request: ComponentRequest):
    summary = analyze_component(request.name)
    return {"component": request.name, "summary": summary}


# Load API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=api_key)

# Use the new API method
model = genai.GenerativeModel("gemini-1.5-flash")

response = model.generate_content("Give me a motivational quote about teamwork.")
print(response.text)

try:
    response = model.generate_content("What’s agentic AI?")
    print(response.text)
except Exception as e:
    print(f"Error: {e}")
with open("output.txt", "w") as f:
    f.write(response.text)


#for html files
from fastapi.staticfiles import StaticFiles

app.mount("/", StaticFiles(directory="static", html=True), name="static")
