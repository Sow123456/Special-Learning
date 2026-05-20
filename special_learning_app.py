import streamlit as st
import random
from curriculum_data import CURRICULUM_DATA

# Page configuration
st.set_page_config(page_title="What Am I? - Fun Learning", page_icon="🌟", layout="wide")

# Custom CSS for accessibility
st.markdown("""
    <style>
    .clue-text {
        font-size: 32px !important;
        font-weight: bold;
        color: #2E4053;
        text-align: center;
        margin-bottom: 30px;
        padding: 20px;
        background-color: #F4F6F7;
        border-radius: 15px;
    }
    .stButton>button {
        width: 100%;
        height: 60px;
        font-size: 20px !important;
        font-weight: bold;
        border-radius: 10px;
    }
    .score-box {
        font-size: 24px;
        font-weight: bold;
        color: #FFD700;
        text-align: center;
        padding: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize Session State
if 'category' not in st.session_state:
    st.session_state.category = "Fruits"
if 'question_index' not in st.session_state:
    st.session_state.question_index = 0
if 'stars' not in st.session_state:
    st.session_state.stars = 0
if 'message' not in st.session_state:
    st.session_state.message = ""
if 'options' not in st.session_state:
    st.session_state.options = []

def get_new_options(correct_item, category_items):
    # Pick 3 random incorrect items
    others = [item for item in category_items if item['answer'] != correct_item['answer']]
    wrong_samples = random.sample(others, min(3, len(others)))
    options = [correct_item] + wrong_samples
    random.shuffle(options)
    return options

def reset_category():
    st.session_state.question_index = 0
    st.session_state.message = ""
    st.session_state.options = []

# Sidebar for category selection
st.sidebar.title("🌈 Topics")
selected_category = st.sidebar.radio("Pick one to learn:", list(CURRICULUM_DATA.keys()), on_change=reset_category)
st.session_state.category = selected_category

# Display Stars in Sidebar
st.sidebar.markdown(f'<div class="score-box">⭐ Stars: {st.session_state.stars}</div>', unsafe_allow_html=True)

# Main App Logic
current_questions = CURRICULUM_DATA[st.session_state.category]

if st.session_state.question_index < len(current_questions):
    question_data = current_questions[st.session_state.question_index]
    
    # Generate options if not already in session state for this question
    if not st.session_state.options or st.session_state.message == "🌟 GREAT JOB! 🌟":
         st.session_state.options = get_new_options(question_data, current_questions)
         if st.session_state.message == "🌟 GREAT JOB! 🌟":
             st.session_state.message = ""

    # Display Clues
    clue_html = f'<div class="clue-text">{" ".join(question_data["clues"])} <br> What am I?</div>'
    st.markdown(clue_html, unsafe_allow_html=True)
    
    # Display Options in a 2x2 Grid
    cols1 = st.columns(2)
    cols2 = st.columns(2)
    all_cols = cols1 + cols2
    
    for i, option in enumerate(st.session_state.options):
        with all_cols[i]:
            st.markdown(f"<h1 style='text-align: center; font-size: 80px;'>{option['emoji']}</h1>", unsafe_allow_html=True)
            
            button_label = f"THIS IS {option['answer'].upper()}"
            if st.button(button_label, key=f"btn_{i}_{st.session_state.question_index}", use_container_width=True):
                if option['answer'] == question_data['answer']:
                    st.session_state.stars += 1
                    st.session_state.question_index += 1
                    st.session_state.message = "🌟 GREAT JOB! 🌟"
                    st.balloons()
                    st.rerun()
                else:
                    st.session_state.message = "❌ NOT THAT ONE! TRY AGAIN! ❌"
                    st.toast(f"Try a different {st.session_state.category}!")

    # Show message
    if st.session_state.message:
        st.markdown(f"<h3 style='text-align: center; color: #E74C3C;'>{st.session_state.message}</h3>", unsafe_allow_html=True)

    # Progress Info
    st.markdown(f"<p style='text-align: center;'>Question {st.session_state.question_index + 1} of {len(current_questions)}</p>", unsafe_allow_html=True)

else:
    st.markdown(f'<div class="clue-text">🎉 You finished all {len(current_questions)} {st.session_state.category} riddles! 🎉</div>', unsafe_allow_html=True)
    if st.button("Start Again"):
        st.session_state.question_index = 0
        st.session_state.message = ""
        st.session_state.options = []
        st.rerun()
    st.write("Pick a new topic from the sidebar to keep learning!")

st.info("Tip: Look at the pictures and pick the right one!")
