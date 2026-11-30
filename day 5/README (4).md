# Agentic AI Workshop

## Day 5: PrepPal Memory & RAG

PrepPal, an interview coach agent, now has per-student memory and a knowledge base
(LangChain + Groq `openai/gpt-oss-20b` + ChromaDB).

### What it covers
- 3 kinds of memory: short-term (`thread_id`), long-term (Google Sheet), knowledge (ChromaDB)
- `InMemorySaver` with `thread_id` for one chat per student
- Embeddings and semantic search with ChromaDB
- RAG: `search_knowledge` tool retrieves the trusted answer before scoring
- Tests with fresh thread ids

### Tools
- `get_question`, `log_score`, `get_progress` (from Day 4)
- `search_knowledge(question)`: finds trusted answers and tips by meaning

### Run it
1. Open `Day5_PrepPal_Memory_and_RAG.ipynb` in Google Colab.
2. Add `GROQ_API_KEY` in Colab Secrets (or paste it when asked).
3. Allow Google sign-in (for Sheets).
4. Run cells in order (Part A first).

The API key is never stored in this repo.
