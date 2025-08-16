from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"], 
)

@app.get("/chat")
async def get_data(message:str=None):
    req=requests.get(f"{os.getenv("AI_HOST")}/chat?message={message}")
    if req.status_code==200:
        data=req.json()
        return {
            "message":data['message'],
        }
    else:
        return {"message":f"erreur {req.status_code}"}

@app.get("/gemini")
async def get_data(message:str=None):
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    response = client.models.generate_content(
    model="gemini-2.5-pro", contents=message
    )
    return {
        "message":response.text,
    }
   