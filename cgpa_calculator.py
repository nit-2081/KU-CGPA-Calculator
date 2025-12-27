# cgpa_calculator.py
from dataclasses import dataclass
from typing import List, Tuple, Dict

GRADE_TO_GP ={
    "A" : 4.0,
    "A-": 3.7,
    "B+": 3.3,
    "B" : 3.0,
    "B-": 2.7,
    "C+": 2.3,
    "C" : 2.0,
    "C-": 1.7,
    "D": 1.0,
    "F": 0.0
}


@dataclass
class Course:
    name: str = ""
    credits: float = 0.0
    gp: float = 0.0
    grade: str = ""


def semester_gpa(courses: List[Course]) -> Tuple[float, float]:
    credits = sum(c.credits for c in courses)
    qp = sum(c.credits * c.gp for c in courses)
    gpa = qp / credits if credits > 0 else 0.0
    return credits, qp, gpa

def compute_all(semesters: Dict[int, List[Course]]) -> Tuple[float, float, float]:
    cum_credits = 0.0
    cum_qp = 0.0
    summary = []

    for sem  in range(1, 9):
        course = semesters.get(sem, [])

        sem_credits, sem_qp, sem_gpa = semester_gpa(course)

        cum_credits += sem_credits
        cum_qp += sem_qp

        cgpa = (cum_qp / cum_credits) if cum_credits > 0 else 0.0

        summary.append({
            "semester": sem,
            "credits": sem_credits,
            "gpa": sem_gpa,
            "cgpa": cgpa,
            "quality_points": sem_qp,
        })

    final_cgpa = (cum_qp / cum_credits) if cum_credits > 0 else 0.0
    return summary, cum_credits, final_cgpa