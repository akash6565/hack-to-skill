import streamlit as st
from misinformation_detector import MisinformationDetector
from education_engine import EducationEngine
import tempfile
import json

# Initialize components
detector = MisinformationDetector()
educator = EducationEngine()

st.title("🇮🇳 Misinformation Shield for India")
st.caption("AI-powered tool to combat fake news and digital deception")

# Input Section
content_type = st.radio("Input type:", ["Text", "Image"])
content = ""

if content_type == "Text":
    content = st.text_area("Paste suspicious content:", height=200)
elif content_type == "Image":
    uploaded = st.file_uploader("Upload suspicious image:", type=["jpg", "png", "jpeg"])
    if uploaded:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
            tmp.write(uploaded.read())
            content = tmp.name

# Analysis Section
if st.button("Analyze Content"):
    if not content:
        st.warning("Please provide content")
    else:
        with st.spinner("Detecting misinformation..."):
            try:
                # Route based on content type
                if content_type == "Text":
                    analysis = detector.analyze_text(content)
                    
                    st.subheader("Analysis Results")
                    st.json(analysis)
                    
                    # Generate educational content
                    if "key_issues" in analysis and analysis["key_issues"]:
                        with st.expander("Learn about these manipulation techniques"):
                            lesson = educator.generate_interactive_lesson(analysis["key_issues"][0])
                            st.markdown(lesson)
                        
                        with st.expander("Real-world case study"):
                            case_study = educator.generate_case_study(analysis["key_issues"][0])
                            st.markdown(case_study)
                
                elif content_type == "Image":
                    analysis = detector.analyze_image(content)
                    st.subheader("Image Analysis Results")
                    st.json(analysis)
                    
            except Exception as e:
                st.error(f"Error during analysis: {str(e)}")
                st.info("Please check your Google Cloud project setup and model access")

# Educational Section
st.sidebar.header("Digital Literacy Hub")
if st.sidebar.button("Generate Misinformation Quiz"):
    try:
        quiz = educator.generate_quiz()
        for i, q in enumerate(quiz["questions"]):
            st.sidebar.subheader(f"Question {i+1}: {q['question']}")
            for j, opt in enumerate(q["options"]):
                st.sidebar.write(f"{j+1}. {opt}")
            st.sidebar.markdown(f"**Answer:** {q['options'][q['answer']]}")
            st.sidebar.caption(f"Explanation: {q['explanation']}")
    except:
        st.sidebar.warning("Could not generate quiz. Please try again.")