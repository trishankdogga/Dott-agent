# Day 8: PrepPal AI Workforce with a Supervisor

PrepPal is an AI interview coach for B.Tech students. On Day 8 it becomes a team of agents managed by a supervisor (LangGraph + Groq).

## Team
| Agent | Job |
|---|---|
| Supervisor | Decides who works next |
| Coach | Gives questions and tips, scores answers using the answer key (RAG) |
| Content | Drafts posts for mentors (`Mentor:` messages) |
| Mentor approval | Pauses with `interrupt()` until the mentor says yes/no |
| Records | Saves approved scores to `data/scores.csv` |

## Flow
```
START → supervisor → coach | content | mentor_approval → records / reject → supervisor → END
```

## Tech
LangChain, LangGraph, Groq `openai/gpt-oss-120b`, ChromaDB, Pydantic, logging.

## Run
1. Open `Day8_PrepPal_Supervisor_Team.ipynb` in Google Colab.
2. Add `GROQ_API_KEY` to Colab Secrets.
3. Run all cells in order.

API keys are never stored in this repo.
