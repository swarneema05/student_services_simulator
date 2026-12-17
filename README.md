# Student Services & Academic Simulator

A menu-driven Python program where a student logs in with their Student ID and can view their profile, estimate their SGPA, check library records and see class averages.

## Features
- Student login by Student ID or exact full name
- Profile with enrolled subjects, credits and an attendance warning (below 75%)
- Update enrolled subjects and add missing student details
- SGPA(absoulute) simulator: enter expected marks, get an estimated SGPA and possible backlogs (SGPA translates 1:1 into a percentage i.e. SGPA x 10)
- Library dashboard: active issued books with due dates, and full borrowing history
- Class subject averages (mid-sem, out of 50). Only averages are shown, never other students' marks
- Semester incentive points estimator

## Tech used
- Python 3
- Built-in `csv` and `datetime` modules

## How to run
1. Download or clone this repository.
2. Keep all `.py` files and both `.csv` files in the same folder.
3. Run: `python main.py`

## Data
All student and library data in the CSV files is fictional and made for demonstration only.

## Planned improvements
- Faculty login, so only faculty can add students and edit records
- Login by Student ID only, for privacy
- SGPA simulator that uses stored mid-sem marks
- Reverse SGPA calculator (target SGPA to required marks).
