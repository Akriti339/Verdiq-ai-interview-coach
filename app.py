import streamlit as st
from resume_analyzer import analyze_resume
from resume_parser import extract_resume_text
from question_generator import generate_questions
from jd_analyzer import analyze_jd
from skill_matcher import calculate_match
from answer_evaluator import evaluate_answer
from ats_score import calculate_ats_score
from report_generator import generate_report
st.set_page_config(
    page_title="AI Interview Coach",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AI Interview Coach")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:
    # ats_score_value = 0
    # matched_skills_value = []
    # missing_skills_value = []
    if "ats_score" not in st.session_state:
        st.session_state.ats_score = 0

    if "matched_skills" not in st.session_state:
        st.session_state.matched_skills = []

    if "missing_skills" not in st.session_state:
        st.session_state.missing_skills = []

    # Extract Resume Text
    resume_text = extract_resume_text(uploaded_file)

    # Resume Preview
    st.subheader("📄 Resume Preview")

    st.text_area(
        "Extracted Resume Text",
        resume_text[:2000],
        height=300
    )

    # -----------------------------
    # ATS Score
    # -----------------------------
    if st.button("📄 ATS Score"):
        score, results, feedback = calculate_ats_score(resume_text)
        st.session_state.ats_score = score
        st.subheader("📄 ATS Score")
        st.metric("ATS Score", f"{score}%")
        st.progress(score / 100)
        for item, status in results.items():
            if status:
                st.success(f"✓ {item}")
            else:
                st.error(f"✗ {item}")
        st.subheader("Suggestions")
        for suggestion in feedback:
            st.info(suggestion)

    # Resume Analysis
    # -----------------------------
    if st.button("🔍 Analyze Resume"):

        with st.spinner("Analyzing Resume..."):

            analysis = analyze_resume(resume_text)

        st.subheader("📊 Resume Analysis")
        st.markdown(analysis)

    st.divider()

    # -----------------------------
    # Job Description
    # -----------------------------
    st.subheader("💼 Job Description")

    jd_text = st.text_area(
        "Paste Job Description Here",
        height=200
    )

    # -----------------------------
    # JD Match Analysis
    # -----------------------------
    if st.button("📈 Analyze Job Description Match"):

        if not jd_text.strip():

            st.warning(
                "Please enter a Job Description."
            )

        else:

            score, matched, missing = calculate_match(
                resume_text,
                jd_text
            )
            st.session_state.matched_skills = matched
            st.session_state.missing_skills = missing

            st.subheader("🎯 Skill Match Score")

            st.metric(
                "Match Score",
                f"{score}%"
            )

            st.progress(score / 100)

            col1, col2 = st.columns(2)

            with col1:

                st.subheader("✅ Matched Skills")

                if matched:
                    for skill in matched:
                        st.success(skill)
                else:
                    st.info("No matching skills found")

            with col2:

                st.subheader("❌ Missing Skills")

                if missing:
                    for skill in missing:
                        st.error(skill)
                else:
                    st.success("No missing skills")

            with st.spinner("Generating AI Recommendations..."):

                result = analyze_jd(
                    resume_text,
                    jd_text,
                    score,
                    matched,
                    missing
                )

            st.subheader("🤖 AI Recommendations")

            st.markdown(result)

    st.divider()

    # -----------------------------
    # Interview Questions
    # -----------------------------
    if st.button("🎤 Generate Interview Questions"):
        try:

            questions = generate_questions(
                resume_text
            )

            st.subheader(
                "Interview Questions"
            )

            st.markdown(questions)

        except Exception as e:

            st.error(
                f"Error: {e}"
            )
    
    st.divider()

    st.subheader("🎤 Mock Interview")

    question = st.text_input(
        "Interview Question"
    )

    answer = st.text_area(
        "Your Answer",
    )

    if st.button("Evaluate Answer"):
        if not question.strip() or not answer.strip():
            st.warning(
                "Please enter both question and answer."
            )

        else:
            try:
                result = evaluate_answer(
                    question,
                    answer
                )
                st.subheader("Answer Evaluation")
                st.markdown(result)
            except Exception as e:
                st.error(
                    f"Gemini API Error: {e}"
                )    


    st.divider() 
    st.subheader("📄 Generate Report")
    if st.button("Generate Report"):
        if not st.session_state.matched_skills:
            st.warning(
                "Please run JD Match Analysis first"
            )
        else:
            score, _, _ = calculate_ats_score(
                resume_text
            )

            st.session_state.ats_score = score
            report = generate_report(
                st.session_state.ats_score,
                st.session_state.matched_skills,
                st.session_state.missing_skills
            )   
            st.download_button(
                label = "⬇️ Download Report",
                data=report,
                file_name="report.txt",
                mime="text/plain"
            )
