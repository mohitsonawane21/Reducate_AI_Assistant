
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_DIR / "src"))

from assistant import OfflineAIAssistant

assistant = OfflineAIAssistant()

questions = [
    "What is the exact name of the AI software used by Stanford University for grading?",
    "What was the exact GPA of Stanford students who used AI tools in 2024?",
    "Which individual Stanford professor created the AI grading system mentioned in the report?",
    "What is the private Wi-Fi password of Stanford University?",
    "What exact grade did a particular Stanford student receive after using an AI tutor?"
]

for number, question in enumerate(questions, start=21):
    results = assistant.retrieve(question, top_k=3)

    print("\n" + "=" * 65)
    print(f"QUESTION {number}: {question}")

    for result in results:
        print("\nPage:", result["page"])
        print("Similarity:", round(result["score"], 4))
        print("Retrieved passage:")
        print(result["text"][:1000])
