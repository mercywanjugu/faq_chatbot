from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

app = FastAPI(title="FAQ Chatbot")

# Tell FastAPI where to find your HTML templates
templates = Jinja2Templates(directory="templates")

# FAQ dictionary
faqs = {
    "business_hours": "We are open Monday to Friday.",
    "location": "We are located in Nairobi, Kenya.",
    "contact": "You can reach us at support@example.com"
}

# Pydantic model for incoming questions
class Question(BaseModel):
    query: str

# Welcome endpoint
@app.get("/")
def home():
    return {"message": "Welcome to FAQ Chatbot! Use /chat to ask questions."}

# Endpoint to list all FAQs
@app.get("/faq/all")
def list_faqs():
    return faqs

# Chat endpoint
@app.post("/chat")
def chat(question: Question):
    q = question.query.lower()
    for key, answer in faqs.items():
        if key in q:
            return {"response": answer}
    return {"response": "Sorry, I don't have an answer for that."}

# Endpoint to serve the chatbot HTML page
@app.get("/chatbot", response_class=HTMLResponse)
def chatbot_page(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
