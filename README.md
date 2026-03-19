# AI Resume Screener Agent (RAG + Tool Calling)

This project is an AI-powered Resume Screener built using LangChain, OpenAI, and a vector database (Chroma).

It analyzes resumes against job descriptions and provides:

- Match Score (0–100)
- Strong Matches
- Missing Skills
- Improvement Suggestions

---

## 🚀 Features

- Resume understanding using RAG (Retrieval-Augmented Generation)
- Semantic search using embeddings + vector database
- Tool-calling agent architecture
- Interactive CLI-based AI agent
- Real-time resume vs job description analysis

---

## 🧠 How It Works

1. Resume is loaded and split into chunks
2. Chunks are converted into embeddings
3. Stored in Chroma vector database
4. When user asks a question or provides job description:
   - Relevant chunks are retrieved
   - Passed to LLM
   - LLM generates structured response

---

## 🛠 Tech Stack

- Python
- LangChain (LLM + tools + RAG)
- OpenAI API
- Chroma (Vector Database)
- RecursiveCharacterTextSplitter

---

## 📂 Project Structure
resume-screener/
│
├── main.py # CLI interaction loop
├── agent.py # Agent creation
├── tools.py # Tool definitions
├── retriever.py # RAG setup
├── resume.txt # Resume data
├── requirements.txt
├── .env


---

## ⚙️ Installation

```bash
git clone https://github.com/YOUR_USERNAME/ai-resume-screener-agent.git
cd ai-resume-screener-agent
pip install -r requirements.txt

Create .env file:

OPENAI_API_KEY=your_api_key_here
▶️ Run
python main.py