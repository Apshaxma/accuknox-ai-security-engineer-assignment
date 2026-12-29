# AccuKnox AI Security Engineer Trainee Assignment

## Written assignment

- [PDF](Ashutosh_Pramod_Sharma_AI_Security_Engineer_Assignment.pdf)
- [Word document](Ashutosh_Pramod_Sharma_AI_Security_Engineer_Assignment.docx)
- [Markdown](Ashutosh_Pramod_Sharma_AI_Security_Engineer_Assignment.md)

## Project structure

| Path | Purpose |
| --- | --- |
| `a1/books_api.py` | Fetches Open Library search results and stores them in SQLite. |
| `a1/student_scores.py` | Fetches student scores, prints the average, and generates a bar chart. |
| `a1/csv_to_sqlite.py` | Imports users from CSV into SQLite. |
| `a1/file1.py` | Earlier standalone version of the books API script. |
| `a1/books.db`, `a1/users.db` | Sample SQLite databases. |
| `a1/users.csv` | Sample input for the CSV import. |
| `student_scores.json` | Sample score data served from GitHub and used by the score script. |
| `a1/student_scores.png` | Generated score chart. |
| `requirements.txt`, `a1/requirements.txt` | Python dependencies. |
| `a1/README.md` | Assignment 1 assumptions and script details. |

## Installation

Use Python 3.10 or later. The book and score scripts need internet access for their default data sources.

```bash
git clone https://github.com/Apshaxma/accuknox-ai-security-engineer-assignment.git
cd accuknox-ai-security-engineer-assignment
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the scripts

From the repository root with the virtual environment active:

```bash
python a1/books_api.py
python a1/student_scores.py --output a1/student_scores.png
python a1/csv_to_sqlite.py
```

The books script defaults to a search for `python` with a limit of 20 results. Use `--query` and `--limit` to change the search. The books and CSV scripts replace the contents of their respective tables. Use `--database` with a different path to write to a separate database. The CSV script defaults to `a1/users.csv` and accepts `--csv` for another file with `name` and `email` columns.

The score script uses the repository's public JSON by default. Use `--url` for another endpoint and `--output` to choose where to save the chart.

## Related project

[TripMind AI](https://github.com/Apshaxma/tripmind_ai) is the Python project referenced in the written assignment.
