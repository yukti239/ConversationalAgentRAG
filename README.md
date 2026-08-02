# Conversational Agent with Long-Term Memory using RAG

## Overview

This project is a conversational AI chatbot that remembers previous interactions using Retrieval-Augmented Generation (RAG). Instead of treating every conversation independently, the chatbot stores important information from past conversations in a vector database and retrieves relevant memories whenever required. This allows the chatbot to provide more context-aware and personalized responses.

The project was developed using Python, Streamlit, ChromaDB, Sentence Transformers, and Google's Gemini API.

---

## Live Demo

https://conversationalagentrag-68ggrdl5nfr3cmsuubtfvp.streamlit.app

---

## GitHub Repository

https://github.com/yukti239/ConversationalAgentRAG

---

## Features

- Interactive chatbot built with Streamlit
- Long-term conversation memory
- Retrieval-Augmented Generation (RAG)
- ChromaDB vector database for memory storage
- Semantic search using Sentence Transformers
- Search stored conversations
- View stored memories
- AI-generated conversation summary
- Export conversation history
- Clear conversation memory
- Deployed on Streamlit Community Cloud

---

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Streamlit | User interface |
| Google Gemini API | Response generation |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector database |
| LangChain | RAG workflow support |
| Git & GitHub | Version control |
| Streamlit Community Cloud | Deployment |

---

## Project Structure

```text
ConversationalAgentRAG/
│
├── app.py
├── chatbot.py
├── embeddings.py
├── memory.py
├── rag.py
├── requirements.txt
├── vector_db/
└── README.md
```

---

## Working

The chatbot follows the Retrieval-Augmented Generation workflow.

1. The user enters a message.
2. The message is converted into an embedding using Sentence Transformers.
3. The embedding is compared with previous conversations stored in ChromaDB.
4. The most relevant memories are retrieved.
5. The retrieved memories are combined with the current query.
6. Gemini generates a response using both the retrieved context and the user's current question.
7. The latest conversation is stored back in the vector database for future interactions.

---

## Installation

Clone the repository

```bash
git clone https://github.com/yukti239/ConversationalAgentRAG.git
```

Move to the project folder

```bash
cd ConversationalAgentRAG
```

Install the required dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GOOGLE_API_KEY=YOUR_API_KEY
```

Run the application

```bash
streamlit run app.py
```

---

## Future Scope

Some possible improvements for future versions include:

- Multi-user support
- Voice-based interaction
- Document-based RAG
- Cloud database integration
- User authentication
- Multi-language support
- Memory categorization and tagging

---

GitHub: https://github.com/yukti239

---

## License

This project has been developed for academic and learning purposes.