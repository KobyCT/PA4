import pandas as pd
import streamlit as st
from script import analyze_passage, filter_data_frame
from ui import render_results


st.set_page_config(page_title="VocabMeaning", layout="wide")
st.title("VocabMeaning")
st.write("Discover challenging words (B1+) and understand them.")


with st.sidebar:
    st.header("About the Program")
    st.caption("Created by Chinnatad Rajariddhipariraksha 6730114721")
    st.caption("for Basic Programming for NLP 2209261")
    st.caption("The CEFR levels are estimates by Gemini and may not be accurate.")
    st.caption("The program will detect words from the passage that have CEFR level of B1 or higher, and give the meaning and example of the word. The list of word can be downloaded as a CSV file. Assisting Beginners to understand the passage better.")
    demo = st.button("Try demo", use_container_width=True)

demo_passgae = (
    "She was reluctant to reveal the truth. The oppressive silence "
    "made her hesitate, but she refused to give up."
)

if demo:
    st.session_state.passage = demo_passgae
    st.session_state.result_passage = demo_passgae
    st.session_state.result = pd.DataFrame([
        {"word": "reluctant", "cefr": "B2", "meaning": "Not willing to do something.",
         "example": "He was reluctant to ask for help.", "forms": ["reluctant"]},
        {"word": "reveal", "cefr": "B2", "meaning": "To make something hidden become known.",
         "example": "She revealed the answer.", "forms": ["reveal"]},
        {"word": "oppressive", "cefr": "C1", "meaning": "Making you feel uncomfortable or worried.",
         "example": "The heat was oppressive.", "forms": ["oppressive"]},
        {"word": "hesitate", "cefr": "B2", "meaning": "To pause because you are unsure.",
         "example": "Do not hesitate to ask.", "forms": ["hesitate"]},
        {"word": "give up", "cefr": "B1", "meaning": "To stop trying to do something.",
         "example": "Keep trying; do not give up.", "forms": ["give up"]},
    ])
    st.session_state.is_demo = True

with st.form("analyze"):
    passage = st.text_area(
        "English passage", key="passage", height=220, max_chars=12000,
        placeholder="Paste an English passage here…",
    )
    submitted = st.form_submit_button("Find vocabulary", type="primary")

if submitted:
    print(passage)
    if not passage.strip():
        st.warning("Enter a passage first.")
    else:
        try:
            api_key = st.secrets.get("GEMINI_API_KEY", "")
        except FileNotFoundError:
            api_key = ""
        if not api_key:
            st.error("Add GEMINI_API_KEY to Streamlit Secrets, then try again.")
        else:
            try:
                with st.spinner("Reading your passage…"):
                    raw_df = analyze_passage(passage, api_key)
                    if raw_df.empty:
                        result = pd.DataFrame(columns=["word", "cefr", "meaning", "example"])
                    else:
                        result = filter_data_frame(raw_df, "B1")
                st.session_state.result = result
                st.session_state.result_passage = passage
                st.session_state.is_demo = False
            except Exception as exc:
                st.error(f"Analysis failed ({type(exc).__name__}).")
                st.code(str(exc).replace(api_key, "[REDACTED]")[:2000], language="text")

if "result" in st.session_state:
    if st.session_state.get("is_demo"):
        st.info("Demo results — sample levels and definitions, not a live Gemini analysis.")
    if passage != st.session_state.result_passage:
        st.caption("Results below belong to the last analyzed passage. Submit again to update them.")
    render_results(st.session_state.result_passage, st.session_state.result)
else:
    st.info("Paste a passage and select Find vocabulary, or use Try demo.")
