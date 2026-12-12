from pathlib import Path

import streamlit as st

from src.components.footer import footer_home
from src.components.header import header_home
from src.ui.base_layout import style_background_home, style_base_layout


DEMO_DIR = (
    Path(__file__).resolve().parents[3]
    / "ai-attendance-project-landing"
    / "static"
    / "img"
    / "demo"
)


def home_screen():
    header_home()
    style_background_home()
    style_base_layout()

    st.markdown('<div class="home-section-title">Choose your portal</div>', unsafe_allow_html=True)
    student_column, teacher_column = st.columns(2, gap="large")
    with student_column:
        st.markdown(
            """
            <div class="home-portal-card">
                <h3>I'm Student</h3>
                <img src="https://i.ibb.co/844D9Lrt/mascot-student.png" alt="Student portal" />
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button(
            "Student Portal",
            type="primary",
            icon=":material/arrow_outward:",
            icon_position="right",
            width="stretch",
        ):
            st.session_state["login_type"] = "student"
            st.rerun()

    with teacher_column:
        st.markdown(
            """
            <div class="home-portal-card">
                <h3>I'm Teacher</h3>
                <img src="https://i.ibb.co/CsmQQV6X/mascot-prof.png" alt="Teacher portal" />
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button(
            "Teacher Portal",
            type="primary",
            icon=":material/arrow_outward:",
            icon_position="right",
            width="stretch",
        ):
            st.session_state["login_type"] = "teacher"
            st.rerun()

    st.markdown('<div class="home-section-title">A look inside</div>', unsafe_allow_html=True)
    demo_columns = st.columns(3, gap="medium")
    demos = [
        ("snap-teacher-flow-5.2-photo-attendance.png", "Photo attendance review"),
        ("snap-teacher-flow-5.1-voice-attendance.png", "Voice attendance review"),
        ("snap-student-flow-3-dashboard.png", "Student attendance dashboard"),
    ]
    for column, (filename, caption) in zip(demo_columns, demos):
        with column:
            image_path = DEMO_DIR / filename
            if image_path.is_file():
                st.image(str(image_path), caption=caption, width="stretch")
            else:
                st.warning(f"Demo image is missing: {filename}")

    st.markdown(
        """
        <section class="home-intro">
            <p class="home-eyebrow">PROJECT OVERVIEW</p>
            <h2>Class attendance, from enrolment to review.</h2>
            <p>
                SnapClass brings course setup, student enrolment, and attendance
                records into one classroom workflow. Teachers can take attendance
                from class photos or use enrolled voice profiles.
            </p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="home-section-title">What you can do</div>', unsafe_allow_html=True)
    feature_columns = st.columns(3, gap="medium")
    features = [
        (
            "01 · Set up a class",
            "Create subjects, manage student rosters, and share a join code or QR "
            "so students can enrol.",
        ),
        (
            "02 · Record attendance",
            "Match enrolled face profiles from classroom photos, or use voice "
            "matching when students have added a voice sample.",
        ),
        (
            "03 · Review the results",
            "Check detected present and absent students before confirming a session. "
            "Students and teachers can view attendance summaries.",
        ),
    ]
    for column, (title, description) in zip(feature_columns, features):
        with column:
            number, heading = title.split(" · ", 1)
            st.markdown(
                f"""
                <div class="home-feature-card">
                    <p class="home-card-number">{number}</p>
                    <h3>{heading}</h3>
                    <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown('<div class="home-section-title">How it works</div>', unsafe_allow_html=True)
    workflow_columns = st.columns(4, gap="small")
    workflow_steps = [
        ("1", "Create a subject", "The teacher creates a course and shares its enrolment code."),
        ("2", "Join the class", "Students enrol and register a face profile; voice is optional."),
        ("3", "Take attendance", "The teacher selects a subject and uses photos or voice."),
        ("4", "Confirm and view", "The teacher reviews results, saves the session, and checks records."),
    ]
    for column, (number, title, description) in zip(workflow_columns, workflow_steps):
        with column:
            st.markdown(
                f"""
                <div class="home-step-card">
                    <span class="home-step-number">{number}</span>
                    <h3>{title}</h3>
                    <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        """
        <p class="home-note">
            Supabase is optional; the app can use its local JSON data store when
            cloud credentials are not configured. Attendance matches should be
            reviewed by the teacher before saving.
        </p>
        """,
        unsafe_allow_html=True,
    )

    footer_home()
