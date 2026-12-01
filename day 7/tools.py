import csv, os, random
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.2, max_retries=3)

QUESTION_BANK = {
    "python": ["What is the difference between a list and a tuple?", "What does a decorator do?", "What is the difference between == and is?"],
    "dbms":   ["What is a primary key?", "What is normalization?", "Difference between DELETE and TRUNCATE?"],
    "os":     ["What is a deadlock?", "Process vs thread?", "What is virtual memory?"],
    "dsa":    ["Array vs linked list?", "What is time complexity of binary search?", "Stack vs queue?"],
}

ANSWER_KEY = {
    "What is a primary key?": "Uniquely identifies each row; cannot be NULL or repeat; one per table.",
    "What is normalization?": "Organizes data to reduce redundancy by splitting tables (1NF, 2NF, 3NF).",
    "Difference between DELETE and TRUNCATE?": "DELETE removes selected rows with WHERE and can roll back; TRUNCATE removes all rows fast.",
    "What is the difference between a list and a tuple?": "List is mutable []; tuple is immutable (), faster, hashable.",
    "What does a decorator do?": "Wraps a function to add behaviour without changing its code, using @name.",
    "What is the difference between == and is?": "== compares values; is compares object identity.",
    "What is a deadlock?": "Processes wait forever for each other's resources; mutual exclusion, hold and wait, no preemption, circular wait.",
    "Process vs thread?": "Process has its own memory; thread is lighter and shares the process memory.",
    "What is virtual memory?": "Uses disk as extra RAM via paging so programs can exceed physical memory.",
    "Array vs linked list?": "Array: contiguous, O(1) access. Linked list: pointers, fast insert/delete, O(n) access.",
    "What is time complexity of binary search?": "O(log n) on a sorted array, halving each step.",
    "Stack vs queue?": "Stack is LIFO; queue is FIFO.",
}

FIELDS = ["name", "topic", "question", "answer", "score", "feedback"]

def get_question(topic: str) -> str:
    return random.choice(QUESTION_BANK[topic.lower().strip()])

def save_score(attempt: dict, path: str = "data/scores.csv") -> None:
    os.makedirs("data", exist_ok=True)
    is_new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if is_new:
            writer.writeheader()
        writer.writerow({k: attempt[k] for k in FIELDS})
