# Presidential Towers Chatbot MVP

A semantic search chatbot built with **FastAPI**, **FAISS**, and **Sentence Transformers** to search community posts for residents of Presidential Towers, Chicago.

---

## 🚀 Features
- Semantic search using FAISS index  
- FastAPI backend with `/search` endpoint  
- Clean frontend UI (HTML/CSS/JS)  
- PT‑themed styling with background image  
- Works fully offline after setup  

---

## 📦 Project Structure
backend/
│   app/
│   │   └── main.py
│   ├── faiss_index.bin
│   └── synthetic_posts.json

frontend/
│   ├── index.html
│   ├── styles.css
│   ├── script.js
│   └── images/
│       ├── pt-bg.jpg
│       └── logo.png

🛠️ Setup Instructions

1️⃣ Clone the repo
git clone https://github.com/Anvesh217/presidential-towers-chatbot.git
cd presidential-towers-chatbot

2️⃣ Create a virtual environment
python -m venv .venv

Activate it (Windows):
.venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run the backend
uvicorn app.main:app --reload

Backend will run at:
http://127.0.0.1:8000

5️⃣ Open the frontend
frontend/index.html
Or use VS Code → Right‑click → Open with Live Server

🔍 Example Search
Try:
anyone selling bed frame

📝 Notes
FAISS index is included so search works immediately
No database required
Everything runs locally

## 🖼️ Demo Preview

Here’s how the chatbot looks in action:

![Presidential Towers Community Search](frontend/images/ui-preview.jpg)