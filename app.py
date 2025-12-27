# app.py
import streamlit as st

from cgpa_calculator import Course, GRADE_TO_GP, compute_all
from pdf_downloader import build_pdf_report

st.set_page_config(page_title="KU CGPA Calculator", layout="wide")
st.title("KU CGPA Calculator (8 Semesters)")

with st.sidebar:
    st.header("Student Info (optional)")
    student_name = st.text_input("Student Name")
    program_name = st.text_input("Program / Department")
    st.divider()
    st.subheader("KU Grade Scale")
    st.write(GRADE_TO_GP)

if "semesters" not in st.session_state:
    st.session_state["semesters"] = {i: [] for i in range(1, 9)}

tabs = st.tabs([f"Semester {i}" for i in range(1, 9)] + ["Results"])

for sem in range(1, 9):
    with tabs[sem - 1]:
        st.subheader(f"Semester {sem}")

        left, right = st.columns([1.2, 1])

        with left:
            name = st.text_input("Course name", key=f"name_{sem}")
            credits = st.number_input("Credits", min_value=0.5, max_value=30.0, step=0.5, key=f"credits_{sem}")
            mode = st.radio("Input type", ["Grade", "Grade Point"], horizontal=True, key=f"mode_{sem}")

            if mode == "Grade":
                grade = st.selectbox("Grade", list(GRADE_TO_GP.keys()), key=f"grade_{sem}")
                gp = GRADE_TO_GP[grade]
            else:
                grade = ""
                gp = st.number_input("Grade Point (0 to 4)", min_value=0.0, max_value=4.0, step=0.1, key=f"gp_{sem}")

            if st.button("Add course", key=f"add_{sem}"):
                st.session_state["semesters"][sem].append(
                    Course(name=name.strip(), credits=float(credits), gp=float(gp), grade=grade)
                )
                st.success("Added.")

        with right:
            st.markdown("#### Courses")
            courses = st.session_state["semesters"][sem]
            if not courses:
                st.info("No courses added yet.")
            else:
                for i, c in enumerate(courses):
                    c1, c2, c3 = st.columns([3, 2, 1])
                    c1.write(f"**{c.name or 'Untitled'}**")
                    c2.write(f"{c.credits:.2f} cr | GP {c.gp:.2f}")
                    if st.button("Delete", key=f"del_{sem}_{i}"):
                        st.session_state["semesters"][sem].pop(i)
                        st.rerun()

with tabs[8]:
    st.subheader("Results")

    semester_summary, total_credits, final_cgpa = compute_all(st.session_state["semesters"])

    st.dataframe(
        [
            {
                "Semester": r["semester"],
                "Credits": round(r["credits"], 2),
                "GPA (Sem)": round(r["gpa"], 3),
                "CGPA (Overall)": round(r["cgpa"], 3),
            }
            for r in semester_summary
        ],
        use_container_width=True,
        hide_index=True,
    )

    c1, c2 = st.columns(2)
    c1.metric("Total Credits", f"{total_credits:.2f}")
    c2.metric("Final Overall CGPA", f"{final_cgpa:.3f}")

    # PDF bytes + download button
    pdf_bytes = build_pdf_report(
        student_name=student_name,
        program_name=program_name,
        semester_summary=semester_summary,
        total_credits=total_credits,
        final_cgpa=final_cgpa,
        semesters=st.session_state["semesters"],
    )

    st.download_button(
        "Download PDF Report",
        data=pdf_bytes,
        file_name="KU_CGPA_Report.pdf",
        mime="application/pdf",
    )
