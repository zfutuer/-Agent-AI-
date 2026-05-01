
# 🚀 Multi-Agent AI Learning System (Pro)

## ✨ Highlights
- 🧠 Multi-Agent Orchestration (Planner / Grader / Analyzer / Tutor)
- 📚 RAG (FAISS vector store)
- ⚙️ Tooling (secure code runner)
- 🌐 Streamlit Web UI
- 🧩 Modular structure (agents / tools / rag)
- 🐳 Docker-ready

## 📦 Structure
```
src/
  agents/
  rag/
  tools/
  config/
app.py
main.py
```

## ⚙️ Setup
```bash
pip install -r requirements.txt
export OPENAI_API_KEY=your_key
```

## ▶️ CLI
```bash
python main.py
```

## 🌐 Web
```bash
streamlit run app.py
```

## 🐳 Docker
```bash
docker build -t multi-agent-ai .
docker run -p 8501:8501 multi-agent-ai
```
