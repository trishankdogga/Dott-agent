from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt
from tools import llm, ANSWER_KEY, save_score

class Attempt(BaseModel):
    """A scored interview answer."""
    name: str = Field(description="Student's first name")
    topic: Literal["python", "dbms", "os", "dsa"] = Field(description="Interview topic")
    question: str = Field(description="The interview question")
    answer: str = Field(description="The student's answer")
    score: int = Field(description="Score from 0 to 10 compared with the model answer", ge=0, le=10)
    feedback: str = Field(description="One short improvement tip")

class PrepState(TypedDict, total=False):
    name: str
    topic: str
    question: str
    answer: str
    attempt: dict
    approved: bool
    reply: str

scorer = llm.with_structured_output(Attempt)

def coach(state: PrepState) -> dict:
    key = ANSWER_KEY.get(state["question"], "No model answer; use your knowledge.")
    prompt = (f"Score this interview answer out of 10 against the model answer.\n"
              f"Student: {state['name']}\nTopic: {state['topic']}\nQuestion: {state['question']}\n"
              f"Model answer: {key}\nStudent answer: {state['answer']}")
    return {"attempt": scorer.invoke(prompt).model_dump()}

def mentor_approval(state: PrepState) -> dict:
    decision = interrupt({"question": "Approve this score?", "attempt": state["attempt"]})
    return {"approved": str(decision).strip().lower() in ("yes", "y")}

def records(state: PrepState) -> dict:
    a = state["attempt"]
    save_score(a)
    return {"reply": f"Saved! {a['name']}, {a['topic']}: {a['score']}/10. Tip: {a['feedback']}"}

def reject(state: PrepState) -> dict:
    return {"reply": "Your mentor will review this answer and get back to you."}

def after_approval(state: PrepState) -> str:
    return "records" if state["approved"] else "reject"

builder = StateGraph(PrepState)
builder.add_node("coach", coach)
builder.add_node("mentor_approval", mentor_approval)
builder.add_node("records", records)
builder.add_node("reject", reject)
builder.add_edge(START, "coach")
builder.add_edge("coach", "mentor_approval")
builder.add_conditional_edges("mentor_approval", after_approval,
                              {"records": "records", "reject": "reject"})
builder.add_edge("records", END)
builder.add_edge("reject", END)
graph = builder.compile(checkpointer=InMemorySaver())
