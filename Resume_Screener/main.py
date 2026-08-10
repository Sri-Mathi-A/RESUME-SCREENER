"""
Resume Screening System
------------------------
A simple offline, no-external-library tool that compares resumes
against a job description using keyword matching and ranks candidates
by match percentage.
"""

import os
import string

# -----------------------------
# Configuration
# -----------------------------
JD_PATH = "job_description.txt"
RESUME_FOLDER = "resumes"
RESULTS_PATH = "results.txt"

STOP_WORDS = {
    "the", "is", "am", "are", "was", "were", "be", "been",
    "a", "an", "and", "or", "of", "to", "for", "in", "on",
    "at", "by", "with", "from", "as", "that", "this", "it",
    "its", "their", "our", "your", "my", "you", "i", "we",
    "they", "he", "she", "them", "his", "her"
}


# -----------------------------
# File Handling
# -----------------------------
def read_file(filepath):
    """Read a text file and return its contents. Returns '' if not found."""
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"File not found: {filepath}")
        return ""


# -----------------------------
# Text Preprocessing
# -----------------------------
def preprocess(text):
    """Lowercase, strip punctuation, and split text into a list of words."""
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text.split()


def extract_keywords(word_list):
    """Remove stop words and single-character tokens, return a set of keywords."""
    keywords = set()
    for word in word_list:
        if word not in STOP_WORDS and len(word) > 1:
            keywords.add(word)
    return keywords


# -----------------------------
# Loading Data
# -----------------------------
def load_job_keywords(jd_path):
    words = preprocess(read_file(jd_path))
    return extract_keywords(words)


def load_resume_keywords(resume_folder):
    """Read every .txt resume in the folder and extract keywords for each."""
    resume_keywords = {}

    if not os.path.exists(resume_folder):
        print("Resume folder not found.")
        return resume_keywords

    for filename in sorted(os.listdir(resume_folder)):
        if filename.endswith(".txt"):
            filepath = os.path.join(resume_folder, filename)
            words = preprocess(read_file(filepath))
            resume_keywords[filename] = extract_keywords(words)

    return resume_keywords


# -----------------------------
# Calculate Resume Match Score
# -----------------------------
def calculate_match(jd_keywords, resume_keywords):
    matched = jd_keywords.intersection(resume_keywords)
    missing = jd_keywords.difference(resume_keywords)
    extra = resume_keywords.difference(jd_keywords)

    if len(jd_keywords) == 0:
        score = 0
    else:
        score = (len(matched) / len(jd_keywords)) * 100

    return matched, missing, extra, score


def compare_all_resumes(jd_keywords, resume_keywords):
    results = {}
    for name, keywords in resume_keywords.items():
        matched, missing, extra, score = calculate_match(jd_keywords, keywords)
        results[name] = {
            "matched": matched,
            "missing": missing,
            "extra": extra,
            "score": score,
        }
    return results


# -----------------------------
# Rank Candidates
# -----------------------------
def rank_candidates(results):
    ranking = [(name, data["score"]) for name, data in results.items()]
    ranking.sort(key=lambda x: x[1], reverse=True)
    return ranking


# -----------------------------
# Display Results
# -----------------------------
def display_results(results):
    print("\n\n========== RESUME ANALYSIS ==========\n")
    for name, result in results.items():
        print("Resume:", name)
        print("\nMatched Keywords:")
        print(", ".join(sorted(result["matched"])) or "(none)")
        print("\nMissing Keywords:")
        print(", ".join(sorted(result["missing"])) or "(none)")
        print("\nExtra Keywords:")
        print(", ".join(sorted(result["extra"])) or "(none)")
        print("\nMatch Score:", round(result["score"], 2), "%")
        print("-" * 60)


def display_ranking(ranking):
    print("\n\n========== CANDIDATE RANKING ==========\n")
    for position, (name, score) in enumerate(ranking, start=1):
        print(position, ".", name, "-", round(score, 2), "%")

    if ranking:
        best_candidate = ranking[0]
        print("\nRecommended Candidate:")
        print(best_candidate[0], "with", round(best_candidate[1], 2), "% match")


# -----------------------------
# Save Results To File
# -----------------------------
def save_results(results, ranking, results_path=RESULTS_PATH):
    with open(results_path, "w", encoding="utf-8") as file:
        file.write("RESUME SCREENING REPORT\n")
        file.write("=" * 40 + "\n\n")

        for name, result in results.items():
            file.write("Resume: " + name + "\n")
            file.write("Match Score: " + str(round(result["score"], 2)) + "%\n\n")

            file.write("Matched Skills:\n")
            file.write(", ".join(sorted(result["matched"])) + "\n\n")

            file.write("Missing Skills:\n")
            file.write(", ".join(sorted(result["missing"])) + "\n\n")

            file.write("Extra Skills:\n")
            file.write(", ".join(sorted(result["extra"])) + "\n")

            file.write("\n" + "-" * 40 + "\n\n")

        if ranking:
            file.write("\nRecommended Candidate: ")
            file.write(ranking[0][0])
            file.write(" (" + str(round(ranking[0][1], 2)) + "% match)")

    print(f"\nResults saved successfully to {results_path}")


# -----------------------------
# Core Analysis Pipeline
# -----------------------------
def run_analysis():
    jd_keywords = load_job_keywords(JD_PATH)
    resume_keywords = load_resume_keywords(RESUME_FOLDER)
    results = compare_all_resumes(jd_keywords, resume_keywords)
    ranking = rank_candidates(results)
    return results, ranking


# -----------------------------
# Main Menu
# -----------------------------
def show_menu():
    print("\n")
    print("=" * 40)
    print("      RESUME SCREENING SYSTEM")
    print("=" * 40)
    print("1. Analyze Resumes")
    print("2. Exit")


def analyze():
    print("\nStarting Resume Analysis...\n")

    results, ranking = run_analysis()

    if len(results) == 0:
        print("No resumes found.")
        return

    display_results(results)
    display_ranking(ranking)
    save_results(results, ranking)

    print("\nAnalysis Completed Successfully!")


# -----------------------------
# Program Start
# -----------------------------
def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice: ")

        if choice == "1":
            analyze()
        elif choice == "2":
            print("\nThank you for using Resume Screening System.")
            break
        else:
            print("\nInvalid choice. Try again.")


if __name__ == "__main__":
    main()
