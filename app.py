import streamlit as st

from utils.pdf_parser import extract_text_from_pdf
from utils.matcher import calculate_match_score
from utils.gemini import analyze_resume


# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="AI Resume Intelligence",
    page_icon="🤖",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        font-size: 18px;
        color: #777;
        margin-bottom: 30px;
    }

    .score-box {
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        background-color: #f5f7fa;
        margin-top: 20px;
    }

    .score {
        font-size: 45px;
        font-weight: bold;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">🤖 AI Resume Intelligence</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Analyze your resume against a job description using NLP + Generative AI.'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("📌 About")

    st.write(
        """
        This application analyzes a resume against a
        target job description.

        It uses:

        • PDF text extraction  
        • TF-IDF  
        • Cosine similarity  
        • Google Gemini  
        • Streamlit
        """
    )

    st.divider()

    st.info(
        "Your resume is analyzed locally for text extraction "
        "and then relevant text is sent to Gemini for AI analysis."
    )


# --------------------------------------------------
# INPUT SECTION
# --------------------------------------------------

col1, col2 = st.columns(2)


with col1:

    st.subheader("📄 Upload Resume")

    uploaded_file = st.file_uploader(
        "Upload your resume PDF",
        type=["pdf"]
    )


with col2:

    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the job description here",
        height=250,
        placeholder="Paste the complete job description..."
    )


# --------------------------------------------------
# ANALYZE BUTTON
# --------------------------------------------------

st.divider()

analyze_button = st.button(
    "🚀 Analyze Resume",
    type="primary",
    use_container_width=True
)


if analyze_button:

    if uploaded_file is None:

        st.error("Please upload your resume PDF.")

        st.stop()

    if not job_description.strip():

        st.error("Please enter a job description.")

        st.stop()


    # --------------------------------------------------
    # EXTRACT RESUME TEXT
    # --------------------------------------------------

    with st.spinner("Reading your resume..."):

        resume_text = extract_text_from_pdf(
            uploaded_file
        )


    if not resume_text:

        st.error(
            "Could not extract text from this PDF. "
            "Try a text-based PDF."
        )

        st.stop()


    # --------------------------------------------------
    # CALCULATE MATCH SCORE
    # --------------------------------------------------

    with st.spinner("Calculating job match score..."):

        match_score = calculate_match_score(
            resume_text,
            job_description
        )


    # --------------------------------------------------
    # DISPLAY SCORE
    # --------------------------------------------------

    st.subheader("📊 Resume Match Score")

    st.markdown(
        f"""
        <div class="score-box">
            <div class="score">{match_score}%</div>
            <p>Resume ↔ Job Description Similarity</p>
        </div>
        """,
        unsafe_allow_html=True
    )


    # --------------------------------------------------
    # GEMINI ANALYSIS
    # --------------------------------------------------

    with st.spinner(
        "Gemini is analyzing your resume..."
    ):

        try:

            analysis = analyze_resume(
                resume_text,
                job_description
            )

        except Exception as e:

            st.error(
                f"Gemini API error: {str(e)}"
            )

            st.stop()


    # --------------------------------------------------
    # DISPLAY AI ANALYSIS
    # --------------------------------------------------

    st.divider()

    st.subheader("🧠 AI Analysis")

    st.markdown(analysis)


    # --------------------------------------------------
    # RESUME PREVIEW
    # --------------------------------------------------

    with st.expander("🔍 View Extracted Resume Text"):

        st.text(resume_text)