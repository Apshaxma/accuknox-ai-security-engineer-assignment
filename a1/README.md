# Assignment 1

## Assumptions

- Open Library is used for the books API because it is public and keyless.
- The books table is replaced on each run to avoid duplicate records.
- The score script fetches a public JSON endpoint by default: `student_scores.json` on GitHub.
- The score API is configurable with `--url`.
- The API must return a JSON array whose records use `name` or `student` and `score`, or an object containing a `students` array.
- The CSV must contain `name` and `email` headers.
- CSV imports replace the existing `users` table contents on each run so rerunning the script does not duplicate records.

## Run

```bash
python3 books_api.py
python3 student_scores.py
python3 student_scores.py --url <student-score-api-url>
python3 csv_to_sqlite.py
```
