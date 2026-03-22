# Autonomous Research Paper Summarizer + Critic

An AI-powered system that reads research papers (PDF), generates structured summaries, critiques them, and suggests improvements.

## 🚀 Features
- PDF Parsing (Title, Abstract, Sections)
- TL;DR + Section-wise Summary
- Research Critique Engine
- Paper Scoring System
- Future Work Suggestions

## 🛠️ Tech Stack
- Python
- HuggingFace Transformers
- PyMuPDF
- Streamlit

## 📦 Installation
```bash
git clone https://github.com/your-username/research-summarizer.git
cd research-summarizer
pip install -r requirements.txt
```

## ▶️ Run the App
```bash
streamlit run app.py
```

## 📂 Project Structure
```
├── app.py
├── parser.py
├── summarizer.py
├── critic.py
├── requirements.txt
└── README.md
```

## 🧠 How It Works
1. Upload PDF
2. Extract text
3. Generate summary
4. Perform critique
5. Display results
