# KU CGPA Calculator (Streamlit)

A **Kathmandu University (KU) CGPA Calculator** built using **Streamlit**.  
The application allows students to enter course details semester-wise (total **8 semesters**), calculates:

- Semester GPA  
- Cumulative CGPA after each semester  
- Final Overall CGPA


![alt text](image.png)

It also provides an option to **download the results as a PDF report**.

---

## Project Structure

```
cgpa/
├── app.py                # Streamlit UI
├── cgpa_calculator.py    # CGPA calculation logic
├── pdf_downloader.py     # PDF report generation
├── requirements.txt
└── README.md
```

---

## KU Grading System

| Grade | Grade Point |
|------|-------------|
| A    | 4.0 |
| A−   | 3.7 |
| B+   | 3.3 |
| B    | 3.0 |
| B−   | 2.7 |
| C+   | 2.3 |
| C    | 2.0 |
| C−   | 1.7 |
| D    | 1.0 |
| F    | 0.0 |

---

## Features

- Supports **8 semesters**
- Accepts **letter grades or grade points**
- Automatic **Semester GPA** calculation
- Automatic **Cumulative CGPA** calculation
- Clean **tabular display** of results
- **PDF download** option
- Modular and reusable code structure

---

## Requirements

Install dependencies using:

```bash
pip install -r requirements.txt
```

### requirements.txt

```
streamlit
reportlab
```

---

## How to Run

```bash
streamlit run app.py
```

The application will open in your default web browser.

---

## CGPA Formula Used

```
CGPA = Σ(Grade Point × Credits) / Σ(Credits)
```

- GPA is calculated **per semester**
- CGPA is calculated **cumulatively across semesters**
- **F grade** is counted as **0.0**
- Withdrawn or incomplete courses are **not included**

---

## PDF Report Includes

- Student name and program
- Semester-wise GPA and CGPA
- Total credits and final CGPA
- Course-wise details for each semester

---

## Module Overview

### cgpa_calculator.py
- Handles GPA and CGPA calculations
- Contains the `Course` dataclass
- Semester-wise and overall CGPA logic

### pdf_downloader.py
- Generates PDF reports using **ReportLab**
- Returns PDF bytes for download in Streamlit

### app.py
- Streamlit-based user interface
- Handles user inputs and validation
- Displays GPA/CGPA tables
- Provides PDF download button

---

## Future Improvements

- Excel / CSV export support
- Repeat course handling (latest grade only)
- GPA / CGPA trend charts
- Authentication system

---

## License

This project is intended for **educational use**.  
You are free to modify and extend it.

---

## Author

Developed for **Kathmandu University students**  
by **Nitesh Rajbanshi**

