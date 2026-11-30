# Agentic AI Workshop

## Day 6: PrepPal Workflow with LangGraph

PrepPal becomes a team of specialist agents routed by a LangGraph workflow
(LangChain + LangGraph + Groq `openai/gpt-oss-120b` + ChromaDB + Google Sheets).

### What it covers
- Workflow vs agent; Chain-of-Thought, ReAct, Plan-and-Execute
- Intent classifier with structured output (`Literal`)
- LangGraph: state (`TypedDict`), nodes, edges, conditional edges, `compile`, `stream`
- Specialist agents: practice, tips, progress (each with only the tools it needs)
- Tests that check the route and the answer

### Graph
`START -> classify -> (practice | tips | progress | other) -> END`

### Run it
1. Open `Day6_PrepPal_LangGraph_Workflow.ipynb` in Google Colab.
2. Add `GROQ_API_KEY` in Colab Secrets (or paste it when asked).
3. Allow Google sign-in (for Sheets).
4. Run cells in order (Part A first).

The API key is never stored in this repo.
