from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
import google.generativeai as genai

# Validação da API Key
if not os.getenv("GEMINI_API_KEY"):
    raise Exception("GEMINI_API_KEY não configurada")

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-pro")

app = FastAPI(
    title="AI Integration API",
    description="API para integração com LLM (Gemini) focada em automação e backend",
    version="1.0.0"
)

class RequestBody(BaseModel):
    prompt: str

@app.get("/")
def root():
    return {"message": "AI Integration API is running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/generate")
def generate_text(request: RequestBody):
    try:
        prompt = f"""
Você é um especialista em tecnologia e integração de sistemas.

Responda de forma clara, objetiva e profissional.

Pergunta:
{request.prompt}
"""

        response = model.generate_content(prompt)
        return {"response": response.text}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))