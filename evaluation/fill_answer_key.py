
import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).parent.parent
QUESTIONS_FILE = PROJECT_DIR / "evaluation" / "questions.csv"

# Verified answers from Stanford AI Index Report 2025.
# Page numbers refer to the PDF page numbers.

answer_key = {
    1: (
        "AI in education means using AI tools in the teaching and learning process.",
        "370",
        "Definition of AI in education."
    ),
    2: (
        "AI literacy means understanding how AI works, how to use it, and the risks of using it.",
        "370",
        "Definition of AI literacy."
    ),
    3: (
        "AI education includes AI literacy and technical skills needed to build AI, such as data analysis and identifying and reducing data bias.",
        "370",
        "Definition of AI education."
    ),
    4: (
        "86% of students use AI in their studies.",
        "394",
        "Student AI adoption statistic."
    ),
    5: (
        "61% of faculty use AI in their teaching.",
        "394",
        "Faculty AI adoption statistic."
    ),
    6: (
        "Teachers identify improved productivity, differentiated student learning, better academic support, and preparation for the future as key benefits.",
        "380",
        "Teachers' reported classroom benefits."
    ),
    7: (
        "Teachers are concerned about misuse and academic integrity, reduced student learning or engagement, overreliance, misinformation, bias, and student privacy.",
        "380",
        "Teachers' reported classroom risks."
    ),
    8: (
        "As of November 2024, 10 countries had issued guidance on AI in education: Australia, Belgium, Canada, Japan, New Zealand, South Korea, Ukraine, the United Kingdom, the U.S., and Uruguay.",
        "382",
        "International AI-in-education guidance statistic."
    ),
    9: (
        "The report identifies risks including hallucinated false outputs, bias, reduced critical thinking, misuse of AI, and false accusations of cheating.",
        "368; 380",
        "Risks discussed in the education chapter."
    ),
    10: (
        "Generative AI can improve work efficiency and automate tasks. It is also driving innovation in education and personalized learning.",
        "368",
        "Generative AI's impact on work and education."
    ),
    11: (
        "AI in education means using AI tools in teaching and learning. AI literacy means understanding how AI works, how to use it, and its risks. AI education includes AI literacy plus technical skills to build AI systems.",
        "370",
        "Comparison of the three definitions."
    ),
    12: (
        "AI adoption is higher among students: 86% use AI in their studies, compared with 61% of faculty using AI in teaching. The difference is 25 percentage points.",
        "394",
        "Comparison based on reported adoption statistics."
    ),
    13: (
        "Teachers associate AI with improved productivity, differentiated learning, academic support, and future preparation. Their concerns include misuse, academic integrity, reduced engagement, overreliance, misinformation, bias, and privacy.",
        "380",
        "Combined benefits and risks reported by teachers."
    ),
    14: (
        "AI use is widespread, with 86% of students and 61% of faculty using AI. However, as of early 2025, only 39% of institutions had an AI-related acceptable-use policy. This shows a gap between adoption and institutional policy coverage.",
        "394",
        "AI adoption and university policy statistics."
    ),
    15: (
        "University policies mainly explain how students may use AI for assignments. Guidance on AI education itself is generally handled at the department level, especially in computing departments.",
        "394",
        "Difference between assignment guidance and AI education guidance."
    ),
    16: (
        "AI can improve teacher productivity, support differentiated learning, provide better academic support to students, and help prepare students for the future.",
        "380",
        "Educational benefits identified by teachers."
    ),
    17: (
        "Generative AI can improve productivity by enhancing efficiency and automating tasks. In education, AI can support innovation and personalized learning, while teachers also report productivity benefits.",
        "368; 380",
        "Productivity and personalized learning."
    ),
    18: (
        "The report raises concerns about academic-integrity violations, misuse, reduced student learning and engagement, overreliance, misinformation, bias, privacy, hallucinations, diminished critical thinking, and false accusations of cheating.",
        "368; 380",
        "Education-related risks and ethical concerns."
    ),
    19: (
        "As of November 2024, 10 countries had issued guidance on AI in education. This shows progress in developing rules for AI use in education, although countries have moved faster on usage guidance than on national standards for teaching AI.",
        "382",
        "International progress and its significance."
    ),
    20: (
        "AI literacy helps people understand, use, and evaluate the risks of AI. Technical AI skills help them build AI systems, including analyzing data and identifying and reducing data bias. Both are important for responsible AI use and development.",
        "370; 395",
        "AI literacy and technical AI education."
    ),
}

unanswerable_ids = [21, 22, 23, 24, 25]

with open(QUESTIONS_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    fieldnames = reader.fieldnames
    rows = list(reader)

if not fieldnames or "id" not in fieldnames:
    raise ValueError("The questions.csv file does not contain an id column.")

for row in rows:
    question_id = int(row["id"])

    if question_id in answer_key:
        answer, pages, notes = answer_key[question_id]
        row["expected_answer"] = answer
        row["expected_pages"] = pages
        row["notes"] = notes

    elif question_id in unanswerable_ids:
        row["expected_answer"] = (
            "The report does not provide this information. "
            "The assistant should refuse rather than guess."
        )
        row["expected_pages"] = "Not in document"
        row["notes"] = "Unanswerable question; correct behavior is refusal."

    else:
        print("Warning: No answer key found for question ID:", question_id)

with open(QUESTIONS_FILE, "w", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("=" * 55)
print("ANSWER KEY UPDATED SUCCESSFULLY")
print("=" * 55)
print("Questions updated:", len(rows))
print("Answerable questions:", sum(int(r["id"]) <= 20 for r in rows))
print("Unanswerable questions:", sum(int(r["id"]) in unanswerable_ids for r in rows))
print("Saved to:", QUESTIONS_FILE)
