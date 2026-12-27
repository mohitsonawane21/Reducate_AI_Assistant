
import csv
import time
import psutil
import sys
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).parent.parent
SRC_DIR = PROJECT_DIR / "src"

QUESTIONS_PATH = PROJECT_DIR / "evaluation" / "questions.csv"
OUTPUT_PATH = PROJECT_DIR / "results" / "evaluation_results.csv"

# Allow Python to find assistant.py inside src
sys.path.insert(0, str(SRC_DIR))

from assistant import OfflineAIAssistant

process = psutil.Process()

print("=" * 55)
print("REDUCATE AI ASSISTANT - EVALUATION")
print("=" * 55)

# Load evaluation questions
with open(QUESTIONS_PATH, "r", encoding="utf-8-sig") as file:
    questions = list(csv.DictReader(file))

print("Total questions:", len(questions))
print("\nLoading local AI assistant...")

# Initialize assistant
assistant = OfflineAIAssistant()

results = []

# Evaluate each question
for i, item in enumerate(questions, start=1):

    question = item["question"]

    print(f"\nQuestion {i}/{len(questions)} [{item['type']}]")
    print(question)

    start_time = time.perf_counter()

    try:
        answer, sources = assistant.ask(question)
        status = "Success"

    except Exception as error:
        answer = f"ERROR: {error}"
        sources = []
        status = "Failed"

    response_time = round(
        time.perf_counter() - start_time, 2
    )

    # Python evaluator process memory (not total system memory)
    memory_usage = round(
        process.memory_info().rss / (1024 * 1024), 2
    )

    retrieved_pages = "; ".join(
        str(source["page"]) for source in sources
    )

    result = {
        "id": item["id"],
        "type": item["type"],
        "question": question,
        "expected_answer": item.get("expected_answer", ""),
        "expected_pages": item.get("expected_pages", ""),
        "generated_answer": answer,
        "manual_score": "",
        "evaluation_notes": "",
        "response_time_seconds": response_time,
        "python_process_memory_mb": memory_usage,
        "retrieved_pages": retrieved_pages,
        "status": status
    }

    results.append(result)

    print("Response time:", response_time, "seconds")
    print("Memory usage:", memory_usage, "MB")
    print("Retrieved pages:", retrieved_pages)

# Save results
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

fieldnames = [
    "id",
    "type",
    "question",
    "expected_answer",
    "expected_pages",
    "generated_answer",
    "manual_score",
    "evaluation_notes",
    "response_time_seconds",
    "python_process_memory_mb",
    "retrieved_pages",
    "status"
]

with open(
    OUTPUT_PATH,
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(results)

# Final summary
successful = sum(
    result["status"] == "Success"
    for result in results
)

failed = len(results) - successful

average_time = (
    sum(result["response_time_seconds"] for result in results)
    / len(results)
    if results else 0
)

print("\n" + "=" * 55)
print("EVALUATION COMPLETED")
print("=" * 55)

print("Total questions:", len(results))
print("Successful responses:", successful)
print("Failed responses:", failed)
print("Average response time:", round(average_time, 2), "seconds")

print("\nResults saved to:")
print(OUTPUT_PATH)

print("\nManual scores are intentionally left blank.")
