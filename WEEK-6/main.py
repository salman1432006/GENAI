import csv
import json
import requests
from datetime import datetime
from pathlib import Path

# Configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2"
INPUT_FILE = Path("golden_set.json")
OUTPUT_FILE = Path("baseline_results.csv")
RELEASE_VERSION = "v0.1"
REQUEST_TIMEOUT = 180


def load_golden_questions(path):
    """Load and validate the golden question set."""
    with path.open("r", encoding="utf-8") as file:
        questions = json.load(file)

    if not isinstance(questions, list) or not questions:
        raise ValueError("golden_set.json must contain a non-empty JSON list.")

    required = {"id", "question", "expected_answer", "keywords", "source"}
    for index, item in enumerate(questions, start=1):
        missing = required - item.keys()
        if missing:
            raise ValueError(f"Question {index} is missing fields: {sorted(missing)}")
    return questions


def get_llm_answer(question):
    """Send one question to the local Ollama model and return its answer."""
    payload = {
        "model": MODEL_NAME,
        "prompt": question,
        "stream": False,
        "options": {"temperature": 0}
    }
    response = requests.post(
        OLLAMA_URL, json=payload, timeout=REQUEST_TIMEOUT
    )
    response.raise_for_status()
    answer = response.json().get("response", "").strip()
    if not answer:
        raise RuntimeError("Ollama returned an empty response.")
    return answer


def calculate_score(answer, expected_keywords):
    """Calculate keyword coverage as a percentage."""
    answer_lower = answer.casefold()
    matched = [word for word in expected_keywords
               if word.casefold() in answer_lower]
    missing = [word for word in expected_keywords
               if word.casefold() not in answer_lower]
    score = (len(matched) / len(expected_keywords) * 100
             if expected_keywords else 0.0)
    return round(score, 2), matched, missing


def run_baseline(golden_questions):
    results = []
    total_score = 0.0
    successful_questions = 0

    print("\\n======================================")
    print("GOLDEN QUESTION SET")
    print("======================================")
    print("Total Questions:", len(golden_questions))
    print("Model:", MODEL_NAME)
    print("\\nBASELINE RUN STARTED")

    for index, item in enumerate(golden_questions, start=1):
        print("\\n--------------------------------------")
        print(f"Question {index}: {item['id']}")
        print("Question:", item["question"])

        row = {
            "Question_ID": item["id"],
            "Question": item["question"],
            "Expected_Answer": item["expected_answer"],
            "LLM_Answer": "",
            "Matched_Keywords": "",
            "Missing_Keywords": ", ".join(item["keywords"]),
            "Score": 0,
            "Status": "ERROR",
            "Source": item["source"],
            "Model": MODEL_NAME,
            "Release": RELEASE_VERSION
        }

        try:
            answer = get_llm_answer(item["question"])
            score, matched, missing = calculate_score(answer, item["keywords"])
            status = "PASS" if score >= 60 else "REVIEW"

            row.update({
                "LLM_Answer": answer,
                "Matched_Keywords": ", ".join(matched),
                "Missing_Keywords": ", ".join(missing),
                "Score": score,
                "Status": status
            })
            total_score += score
            successful_questions += 1

            print("\\nLLM Answer:", answer)
            print("\\nExpected Answer:", item["expected_answer"])
            print("Matched Keywords:", matched)
            print("Missing Keywords:", missing)
            print("Score:", score, "%")
            print("Status:", status)

        except (requests.RequestException, ValueError, RuntimeError) as error:
            print("Error:", error)
            print("Check that Ollama is running and the model is available.")

        results.append(row)

    # Save detailed results
    fieldnames = [
        "Question_ID", "Question", "Expected_Answer", "LLM_Answer",
        "Matched_Keywords", "Missing_Keywords", "Score", "Status",
        "Source", "Model", "Release"
    ]
    with OUTPUT_FILE.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    passed = sum(r["Status"] == "PASS" for r in results)
    review = sum(r["Status"] == "REVIEW" for r in results)
    errors = sum(r["Status"] == "ERROR" for r in results)
    average_score = (
        total_score / successful_questions if successful_questions else 0
    )

    print("\\n======================================")
    print("BASELINE EVALUATION SUMMARY")
    print("======================================")
    print("Release Version:", RELEASE_VERSION)
    print("Model:", MODEL_NAME)
    print("Total Questions:", len(golden_questions))
    print("Successful Responses:", successful_questions)
    print("Passed Questions:", passed)
    print("Questions for Review:", review)
    print("Failed Requests:", errors)
    print("Average Keyword Coverage:", round(average_score, 2), "%")
    print("Evaluation Date:", datetime.now().isoformat(timespec="seconds"))
    print("\\nResults saved to:", OUTPUT_FILE)
    print("\\nBASELINE RUN COMPLETED!")
    print(f"Release {RELEASE_VERSION} created successfully.")


def main():
    try:
        questions = load_golden_questions(INPUT_FILE)
        run_baseline(questions)
    except FileNotFoundError:
        print(f"Cannot find {INPUT_FILE}. Keep it in the same folder as main.py.")
    except json.JSONDecodeError as error:
        print(f"Invalid JSON in {INPUT_FILE}: {error}")
    except (ValueError, requests.RequestException) as error:
        print("Unable to start baseline:", error)


if __name__ == "__main__":
    main()
