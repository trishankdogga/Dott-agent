# Agentic AI Workshop

## Day 4: PrepPal Tools & Google Sheets

PrepPal, an interview coach agent, now uses tools (LangChain + Groq `openai/gpt-oss-20b`).

### What it covers
- Tools with `@tool` and docstrings as the tool manual
- Agent with `create_agent` (think, act, observe)
- Pydantic validation (`Literal`, `Field(ge, le)`)
- Saving and reading scores in Google Sheets with `gspread`
- Rate limit handling with `max_retries`

### Tools
- `get_question(topic)`: random question from the bank
- `log_score(...)`: saves a scored answer to the sheet
- `get_progress(name)`: attempts and average score

### Run it
1. Open `Day4_PrepPal_Tools_and_Sheets.ipynb` in Google Colab.
2. Add `GROQ_API_KEY` in Colab Secrets (or paste it when asked).
3. Allow Google sign-in when asked (for Sheets).
4. Run cells in order.

The API key is never stored in this repo.
