import uuid
from langgraph.types import Command
from graph import graph
from tools import QUESTION_BANK, get_question

name = input("Your name: ").strip()

while True:
    topic = input(f"\nTopic {list(QUESTION_BANK)} (or 'quit'): ").strip().lower()
    if topic == "quit":
        break
    if topic not in QUESTION_BANK:
        print("PrepPal: Topic not available.")
        continue
    question = get_question(topic)
    print("PrepPal:", question)
    answer = input("Your answer: ").strip()

    config = {"configurable": {"thread_id": str(uuid.uuid4())}}
    try:
        result = graph.invoke({"name": name, "topic": topic, "question": question, "answer": answer}, config)
        if "__interrupt__" in result:
            a = result["__interrupt__"][0].value["attempt"]
            print(f"\nMENTOR, approve? {a['name']} · {a['topic']} · {a['score']}/10 · tip: {a['feedback']}")
            decision = input("yes / no: ")
            result = graph.invoke(Command(resume=decision), config)
        print("PrepPal:", result["reply"])
    except Exception as e:
        print("PrepPal: Sorry, something went wrong. Please try again.")
        print("   (error:", e, ")")
