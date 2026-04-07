# AI Integration API (Gemini) - V2

Projeto profissional de integração com Inteligência Artificial utilizando a API do Google Gemini.

##  Melhorias
- Health check (/health)
- Root endpoint (/)
- Prompt Engineering
- Tratamento de erros profissional
- Validação de ambiente

## ▶️ Como rodar

pip install -r requirements.txt

Crie um arquivo .env:
GEMINI_API_KEY=sua_chave_aqui

uvicorn main:app --reload

## Teste

http://127.0.0.1:8000/docs