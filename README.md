# FAQ Chatbot

A simple FAQ Chatbot built with **FastAPI** and a lightweight HTML frontend.  
It allows users to ask common questions and get instant answers, either via API or through a web-based chat interface.

---

## 🚀 Features
- FastAPI backend with endpoints:
  - `/` → Welcome message
  - `/faq/all` → List all FAQs
  - `/chat` → Ask a question and get an answer
  - `/chatbot` → Web-based chat interface
- Simple HTML + JavaScript frontend for customer interaction
- Easy to extend with new FAQs

---

## 📂 Project Structure
faq_chatbot/
│── main.py          # FastAPI backend
│── templates/
│    └── index.html  # Chatbot frontend
│── venv/            # Virtual environment (optional)
│── pycache/      # Python cache files


---

## ⚙️ Installation & Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/mercywanjugu/faq_chatbot.git
   cd faq_chatbot
Create and activate a virtual environment:
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

Install dependencies:
pip install fastapi uvicorn jinja2

Run the server:
uvicorn main:app --reload

💻 Usage

    Open your browser at:

        API Docs: http://127.0.0.1:8000/docs (127.0.0.1 in Bing)

        Chatbot UI: http://127.0.0.1:8000/chatbot (127.0.0.1 in Bing)

    Example API request:
    curl -X POST http://127.0.0.1:8000/chat \
     -H "Content-Type: application/json" \
     -d '{"query":"business hours"}'

