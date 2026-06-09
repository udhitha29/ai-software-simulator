# 🤖 AI Software Engineer Simulator

A **Multi-Agent AI System** that automatically generates full software projects using specialized AI roles like Planner, Architect, Coder, Database Designer, Reviewer, and Tester.

Built using **React + FastAPI + JavaScript + Python**, this project simulates a real-world AI engineering team working together to design complete software systems.

---

# 📸 Demo Screenshots

## 🏠 Home Page (AI Interface)
![Home UI](./Screenshot%202026-06-10%20005324.png)

---

## 🧪 AI Generated Output (Test Cases View)
![Output UI](./Screenshot%202026-06-10%20005512.png)

---

# ⚡ Features

- 🧠 Multi-Agent AI System (Planner → Tester workflow)
- 🏗 Architecture generation
- 🗄 Database schema design
- 💻 Code generation
- 🔍 Code review system
- 🧪 Automated test case generation
- 📄 Export project as JSON
- 📄 Export professional PDF report
- 🎨 Modern dark UI dashboard
- ⚡ Real-time AI simulation loading

---

# 🧠 AI Agents Architecture

The system simulates a full software engineering team:

- 📋 **Planner** → Defines requirements
- 🏗 **Architect** → Designs system structure
- 🗄 **Database Designer** → Creates schema
- 💻 **Coder** → Generates implementation
- 🔍 **Reviewer** → Reviews code quality
- 🧪 **Tester** → Creates test cases

---

# 🛠 Tech Stack

## Frontend
- React.js
- Axios
- CSS (Dark UI Design)
- jsPDF (PDF export)

## Backend
- FastAPI
- Python
- REST APIs
- AI Agent Pipeline

---

# 📂 Project Structure
ai-software-simulator/
│
├── backend/
│ ├── main.py
│ ├── agents/
│ └── services/
│
├── frontend/
│ ├── src/
│ │ ├── App.jsx
│ │ └── App.css
│
├── Screenshot 1.png
├── Screenshot 2.png
└── README.md

---

# 🚀 How to Run Locally

## 1️⃣ Backend Setup

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
Backend runs at:

http://127.0.0.1:8000
2️⃣ Frontend Setup
cd frontend
npm install
npm run dev

Frontend runs at:

http://localhost:5174
📄 Export Features
JSON Export → Downloads full AI-generated project structure
PDF Export → Generates professional project report
🎯 Example Prompt
Build a Food Delivery App with user authentication, cart system, payment integration, and admin dashboard
📌 Future Improvements
🔥 Live AI streaming responses
🔥 Real-time agent progress tracker
🔥 Cloud deployment (Vercel + Render)
🔥 Voice input for prompts
🔥 Code execution sandbox
👨‍💻 Author

Udhitha Reddy
