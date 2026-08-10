# Resume Screening System

## Project Overview
The Resume Screening System is a simple text-based application that helps recruiters analyze and compare resumes against a given Job Description (JD).

Organizations often receive many resumes for a single job opening. Manually reviewing every resume is time-consuming and can lead to missing qualified candidates. This project provides an automated method to compare resume content with job requirements and rank candidates based on their relevance.

The system uses text processing and keyword matching techniques to identify suitable candidates.

---

## Problem Statement
Recruiters spend significant time manually comparing resumes with job descriptions. As the number of applications increases, it becomes difficult to efficiently identify the most relevant candidates.

This project aims to provide a simple, cost-effective, and offline solution for resume screening without using external libraries, APIs, or cloud services.

---

## Features
- Read Job Description from a text file
- Read multiple resumes from text files
- Text preprocessing:
  - Convert text to lowercase
  - Remove punctuation
  - Remove unnecessary (stop) words
- Extract important keywords
- Compare resumes with job requirements
- Calculate resume match percentage
- Display:
  - Matched skills
  - Missing skills
  - Additional (extra) skills
- Rank candidates based on score
- Generate a screening report (`results.txt`)
- Simple menu-driven interface

---

## Technologies Used

**Programming Language:**
- Python 3

**Libraries:**
- No external libraries used (standard library only)

**Python Built-in Features Used:**
- File handling
- String operations
- Lists
- Sets
- Dictionaries
- Sorting functions

---

## Project Structure
```
Resume_Screener/
│
├── main.py
│
├── job_description.txt
│
├── resumes/
│   ├── resume1.txt
│   ├── resume2.txt
│   └── resume3.txt
│
├── results.txt
│
└── README.md
```

---

## How It Works
1. `main.py` reads `job_description.txt` and every `.txt` file inside `resumes/`.
2. Each text is preprocessed: lowercased, stripped of punctuation, and split into words.
3. Stop words (like "the", "is", "and") and single-letter words are removed, leaving a set of keywords for the job description and for each resume.
4. Each resume's keyword set is compared against the job description's keyword set to find:
   - **Matched** keywords (present in both)
   - **Missing** keywords (required by the JD but absent from the resume)
   - **Extra** keywords (present in the resume but not required by the JD)
5. A **match score** is calculated as:
   ```
   score = (matched keywords / total JD keywords) * 100
   ```
6. All resumes are ranked from highest to lowest match score.
7. A detailed report is printed on screen and saved to `results.txt`.

---

## How to Run

1. Make sure Python 3 is installed on your system.
2. Place your job description in `job_description.txt`.
3. Place resume text files (`.txt` format) inside the `resumes/` folder.
4. Open a terminal in the `Resume_Screener` folder and run:
   ```
   python main.py
   ```
5. From the menu:
   - Choose **1** to analyze resumes and view the ranking.
   - Choose **2** to exit the program.
6. Check `results.txt` for the saved report.

---

## Sample Output
```
========== CANDIDATE RANKING ==========

1 . resume1.txt - 51.82 %
2 . resume2.txt - 21.82 %
3 . resume3.txt - 11.82 %

Recommended Candidate:
resume1.txt with 51.82 % match
```

---

## Notes / Limitations
- Matching is based purely on keyword overlap, not semantic meaning (e.g., "Python" and "PY" would not be treated as the same skill).
- Only `.txt` resume files are supported; convert PDF/DOCX resumes to plain text before use.
- The stop-word list is a small custom set and can be expanded for better keyword extraction.

## Possible Future Improvements
- Support PDF and DOCX resumes directly
- Weight keywords by importance (e.g., required vs. preferred skills)
- Use synonym matching (e.g., "JS" ↔ "JavaScript")
- Add a simple GUI or web interface
- Export results to CSV/Excel in addition to `results.txt`
