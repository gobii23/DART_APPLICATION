import os
import sys
import json
import re
import streamlit as st
from dotenv import load_dotenv
from google import genai

_HERE = os.path.abspath(os.path.dirname(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

load_dotenv()

# ── Gemini Setup ──────────────────────────────────────────────────────────────
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
gemini_client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="DopaLearn",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"], .stApp {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    background-color: #FDF8F2 !important;
    color: #1C1917 !important;
}

#MainMenu, footer, header { visibility: hidden; }

.block-container {
    max-width: 860px !important;
    padding: 2.5rem 2rem 4rem !important;
    margin: 0 auto !important;
}

h1 {
    font-family: 'Playfair Display', serif !important;
    font-size: 2.8rem !important;
    font-weight: 700 !important;
    color: #1C1917 !important;
    letter-spacing: -0.02em !important;
    line-height: 1.15 !important;
    margin-bottom: 0.25rem !important;
}

h2 {
    font-family: 'Playfair Display', serif !important;
    font-size: 1.7rem !important;
    font-weight: 600 !important;
    color: #1C1917 !important;
    letter-spacing: -0.01em !important;
}

h3 {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    color: #57534E !important;
}

p, li, label, .stMarkdown {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    color: #44403C !important;
    line-height: 1.8 !important;
    font-size: 1rem !important;
}

/* ── App Header ── */
.app-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.25rem 0 2rem 0;
    border-bottom: 2px solid #E7E0D8;
    margin-bottom: 2.5rem;
}

.logo-text {
    font-family: 'Playfair Display', serif;
    font-size: 1.7rem;
    font-weight: 700;
    color: #1C1917;
    letter-spacing: -0.02em;
}

.logo-text span { color: #E8622A; }

.logo-tag {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #A8A29E;
    margin-top: 3px;
}

.header-topic-label {
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #A8A29E;
    margin-bottom: 3px;
    text-align: right;
}

.header-topic-name {
    font-family: 'Playfair Display', serif;
    font-size: 1rem;
    font-weight: 600;
    color: #1C1917;
    text-align: right;
}

/* ── Topic header ── */
.topic-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #FFFFFF;
    border: 2px solid #E7E0D8;
    border-radius: 16px;
    padding: 1.1rem 1.6rem;
    margin-bottom: 1.8rem;
    box-shadow: 0 2px 12px rgba(28,25,23,0.05);
}

.topic-label {
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #A8A29E;
    margin-bottom: 3px;
}

.topic-name {
    font-family: 'Playfair Display', serif;
    font-size: 1.25rem;
    font-weight: 600;
    color: #1C1917;
    letter-spacing: -0.01em;
}

.stage-num {
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #A8A29E;
    margin-bottom: 3px;
    text-align: right;
}

.stage-name {
    font-size: 1rem;
    font-weight: 700;
    color: #E8622A;
    text-align: right;
}

/* ── Stage pill ── */
.stage-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #FFF3ED;
    color: #C04A18;
    font-size: 0.73rem;
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    padding: 5px 14px;
    border-radius: 999px;
    border: 1.5px solid #FBBF9A;
    margin-bottom: 16px;
}

/* ── Hook banner ── */
.hook-banner {
    background: linear-gradient(135deg, #FFF7ED 0%, #FEF3C7 100%);
    border: 2px solid #FCD34D;
    border-radius: 14px;
    padding: 18px 22px;
    margin-bottom: 18px;
    position: relative;
    overflow: hidden;
}

.hook-banner::after {
    content: '⚡';
    position: absolute;
    right: 18px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 2.8rem;
    opacity: 0.12;
    pointer-events: none;
}

.hook-label {
    font-size: 0.65rem;
    font-weight: 800;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #B45309;
    margin-bottom: 7px;
}

.hook-text {
    font-family: 'Playfair Display', serif;
    font-size: 1.15rem;
    font-weight: 600;
    color: #1C1917;
    line-height: 1.5;
    letter-spacing: -0.01em;
}

/* ── Explanation ── */
.lesson-explanation {
    font-size: 1.02rem;
    color: #292524;
    line-height: 1.9;
    margin: 0 0 1.2rem 0;
    padding: 20px 24px;
    background: #FFFFFF;
    border: 1.5px solid #E7E0D8;
    border-radius: 14px;
}

.lesson-explanation b {
    color: #E8622A;
    font-weight: 700;
    background: #FFF3ED;
    padding: 1px 5px;
    border-radius: 4px;
}

/* ── Example card ── */
.example-card {
    background: #F0FDF4;
    border: 1.5px solid #86EFAC;
    border-radius: 14px;
    padding: 16px 22px;
    font-size: 0.97rem;
    color: #14532D;
    line-height: 1.75;
}

.example-label {
    font-size: 0.65rem;
    font-weight: 800;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #16A34A;
    margin-bottom: 7px;
}

/* ── Containers ── */
div[data-testid="stContainer"] {
    background: #FFFFFF !important;
    border: 1.5px solid #E7E0D8 !important;
    border-radius: 20px !important;
    padding: 2rem 2.2rem !important;
    box-shadow: 0 4px 24px rgba(28,25,23,0.06) !important;
}

/* ── Inputs ── */
input[type="text"], .stTextInput input {
    background: #FAFAF9 !important;
    border: 2px solid #E7E0D8 !important;
    border-radius: 12px !important;
    color: #1C1917 !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.75rem 1rem !important;
}

input[type="text"]:focus, .stTextInput input:focus {
    border-color: #E8622A !important;
    box-shadow: 0 0 0 3px rgba(232,98,42,0.1) !important;
    background: #FFFFFF !important;
}

/* ── Selects ── */
.stSelectbox > div > div {
    background: #FAFAF9 !important;
    border: 2px solid #E7E0D8 !important;
    border-radius: 12px !important;
    color: #1C1917 !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}

/* ── Buttons ── */
.stButton > button {
    background: #E8622A !important;
    border: none !important;
    border-radius: 12px !important;
    color: #FFFFFF !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-weight: 700 !important;
    padding: 0.8rem 1.6rem !important;
    width: 100% !important;
    font-size: 1rem !important;
    letter-spacing: 0.01em !important;
    box-shadow: 0 4px 14px rgba(232,98,42,0.28) !important;
    transition: all 0.2s !important;
}

.stButton > button:hover {
    background: #D05220 !important;
    box-shadow: 0 6px 20px rgba(232,98,42,0.38) !important;
    transform: translateY(-1px) !important;
}

/* ── Alerts ── */
.stSuccess {
    background: #F0FDF4 !important;
    border: 1.5px solid #86EFAC !important;
    border-radius: 12px !important;
    color: #14532D !important;
}

.stError {
    background: #FFF1F2 !important;
    border: 1.5px solid #FDA4AF !important;
    border-radius: 12px !important;
    color: #881337 !important;
}

.stWarning {
    background: #FFFBEB !important;
    border: 1.5px solid #FCD34D !important;
    border-radius: 12px !important;
    color: #78350F !important;
}

.stInfo {
    background: #EFF6FF !important;
    border: 1.5px solid #93C5FD !important;
    border-radius: 12px !important;
    color: #1E3A8A !important;
}

/* ── Divider ── */
hr { border-color: #E7E0D8 !important; margin: 1.5rem 0 !important; }

/* ── Progress bar — force orange over Streamlit default blue ── */
div[data-testid="stProgress"] {
    background: transparent !important;
}

div[data-testid="stProgress"] > div {
    background: #EDE7DF !important;
    border-radius: 999px !important;
    height: 8px !important;
    overflow: hidden !important;
}

div[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, #E8622A, #F59E0B) !important;
    border-radius: 999px !important;
    height: 8px !important;
}

/* Older Streamlit progress bar selector */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #E8622A, #F59E0B) !important;
    border-radius: 999px !important;
}

/* ── Radio ── */
.stRadio > div > label {
    background: #FAFAF9 !important;
    border: 2px solid #E7E0D8 !important;
    border-radius: 12px !important;
    padding: 0.9rem 1.2rem !important;
    color: #1C1917 !important;
    cursor: pointer !important;
    width: 100% !important;
    font-size: 0.97rem !important;
    font-weight: 500 !important;
    margin-bottom: 8px !important;
    transition: all 0.15s !important;
}

.stRadio > div > label:hover {
    border-color: #E8622A !important;
    background: #FFF7F4 !important;
}

/* ── Caption ── */
.stCaption {
    color: #A8A29E !important;
    font-size: 0.82rem !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}

/* ── Metrics ── */
div[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 2px solid #E7E0D8 !important;
    border-radius: 16px !important;
    padding: 1.4rem 1rem !important;
    text-align: center !important;
    box-shadow: 0 2px 8px rgba(28,25,23,0.04) !important;
}

div[data-testid="stMetric"] label {
    color: #A8A29E !important;
    font-size: 0.75rem !important;
    font-weight: 700 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}

div[data-testid="stMetricValue"] {
    font-family: 'Playfair Display', serif !important;
    color: #E8622A !important;
    font-size: 2.2rem !important;
    font-weight: 700 !important;
}

/* ── Score strip ── */
.score-strip {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.5rem;
}

.score-text {
    font-size: 0.82rem;
    font-weight: 600;
    color: #A8A29E;
}

/* ── Setup hero ── */
.setup-hero { margin-bottom: 2.5rem; }

.setup-eyebrow {
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #E8622A;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 10px;
}

.setup-eyebrow::before {
    content: '';
    display: inline-block;
    width: 28px;
    height: 2.5px;
    background: #E8622A;
    border-radius: 2px;
}

.setup-sub {
    font-size: 1.08rem;
    color: #78716C;
    line-height: 1.7;
    max-width: 520px;
    margin-top: 0.5rem;
}

.feature-pills {
    display: flex;
    gap: 10px;
    margin-top: 1.4rem;
    flex-wrap: wrap;
}

.feature-pill {
    background: #FFF3ED;
    border: 1.5px solid #FBBF9A;
    border-radius: 999px;
    padding: 5px 14px;
    font-size: 0.78rem;
    font-weight: 600;
    color: #C04A18;
}

/* ── Retry banner ── */
.retry-banner {
    display: flex;
    align-items: center;
    gap: 10px;
    background: #EFF6FF;
    border: 1.5px solid #93C5FD;
    border-radius: 10px;
    padding: 12px 16px;
    font-size: 0.9rem;
    font-weight: 600;
    color: #1D4ED8;
    margin-bottom: 18px;
}

/* ── Complete ── */
.complete-top {
    text-align: center;
    padding: 1.5rem 0 1rem;
}

.complete-emoji {
    font-size: 3.5rem;
    margin-bottom: 10px;
    display: block;
}
</style>
""", unsafe_allow_html=True)


# ── Constants ─────────────────────────────────────────────────────────────────
STAGES = ["Foundation", "Core Concept", "How It Works", "Real-World Use", "Advanced Angle"]
STAGE_ICONS = ["🌱", "💡", "⚙️", "🌍", "🚀"]

# ── Session state ─────────────────────────────────────────────────────────────
defaults = {
    "screen": "setup",
    "topic": "",
    "difficulty": "Intermediate",
    "tone": "Fun",
    "stage_index": 0,
    "correct": 0,
    "total": 0,
    "lesson": None,
    "phase": "lesson",
    "last_correct": None,
    "answer_explanation": "",
    "retry": False,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ── Gemini LLM ────────────────────────────────────────────────────────────────
def call_gemini(prompt: str) -> str:
    response = gemini_client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text


def parse_json(raw: str) -> dict:
    clean = re.sub(r"```json|```", "", raw).strip()
    return json.loads(clean)


def generate_lesson(topic, stage, difficulty, tone):
    prompt = f"""You are a brilliant, warm teacher who explains complex topics the way a great older sibling would: clear, vivid, zero jargon.

Topic: "{topic}"
Stage: "{stage}"
Difficulty: {difficulty}
Tone: {tone}

Write a structured microlesson. Follow these rules strictly:

1. HOOK (1 sentence): A punchy, surprising opening that grabs attention immediately.

2. EXPLANATION (8-14 sentences):
   - Plain everyday English — write as if explaining to a bright 10-year-old
   - Bold exactly ONE key term using **term**
   - Cover: what it is, why it matters, how it connects to something familiar

3. EXAMPLE (1-2 sentences):
   - ONE ultra-specific real-world scenario the learner has personally seen or felt
   - Name something familiar: phone, pizza, school, traffic, YouTube, etc.

4. QUESTION: One MCQ that tests genuine understanding, not memorization.

Return ONLY valid JSON, no markdown fences:
{{
  "hook": "one punchy opening sentence",
  "explanation": "8-14 sentences with one **bolded** key term",
  "example": "1-2 sentences of a hyper-relatable real-world example",
  "question": "MCQ question text",
  "options": ["A) ...", "B) ...", "C) ...", "D) ..."],
  "answer": "A",
  "answer_explanation": "one clear sentence explaining why this is correct"
}}"""
    return parse_json(call_gemini(prompt))


def generate_simpler_lesson(topic, stage, difficulty, tone):
    prompt = f"""A learner just got a question wrong about "{topic}" at the "{stage}" stage.
Re-explain using a COMPLETELY different analogy — even simpler this time.

Return ONLY valid JSON, no markdown fences:
{{
  "hook": "new opening hook with a completely different angle",
  "explanation": "simpler re-explanation with one **bolded** key term",
  "example": "brand new everyday example in 1-2 sentences",
  "question": "easier MCQ question on the same concept",
  "options": ["A) ...", "B) ...", "C) ...", "D) ..."],
  "answer": "A",
  "answer_explanation": "one clear sentence explaining why this is correct"
}}"""
    return parse_json(call_gemini(prompt))


def reset():
    for k, v in defaults.items():
        st.session_state[k] = v


# ── App Header ────────────────────────────────────────────────────────────────
def app_header(show_topic=False):
    if show_topic and st.session_state.topic:
        col_logo, col_right = st.columns([3, 2])
        with col_logo:
            st.markdown("""
            <div style="padding: 0.25rem 0 2rem 0; border-bottom: 2px solid #E7E0D8;">
                <div class="logo-text">Dopa<span>Learn</span></div>
            </div>
            """, unsafe_allow_html=True)
        with col_right:
            st.markdown(f"""
            <div style="padding: 0.25rem 0 2rem 0; border-bottom: 2px solid #E7E0D8; text-align: right;">
                <div class="header-topic-label">Current Topic</div>
                <div class="header-topic-name">{st.session_state.topic}</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="padding: 0.25rem 0 2rem 0; border-bottom: 2px solid #E7E0D8; text-align: center;">
            <div class="logo-text">Dopa<span>Learn</span></div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("<div style='margin-bottom: 2.5rem'></div>", unsafe_allow_html=True)


# ── Topic header ──────────────────────────────────────────────────────────────
def topic_header():
    idx = st.session_state.stage_index
    icon = STAGE_ICONS[idx] if idx < len(STAGE_ICONS) else "⚡"
    stage_name = STAGES[idx] if idx < len(STAGES) else "Complete"
    st.markdown(f"""
    <div class="topic-header">
        <div>
            <div class="topic-label">Learning Topic</div>
            <div class="topic-name">{st.session_state.topic}</div>
        </div>
        <div>
            <div class="stage-num">Stage {idx + 1} of {len(STAGES)}</div>
            <div class="stage-name">{icon} {stage_name}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── Screen: Setup ─────────────────────────────────────────────────────────────
def screen_setup():
    app_header()

    st.markdown("""
    <div style="text-align: center; margin-bottom: 2.5rem;">
        <p style="font-size: 1.05rem; color: #78716C; line-height: 1.7; max-width: 480px; margin: 0 auto;">
            Enter a topic. Get a clear, simple lesson at your level.<br>
            Answer a question. Stuck? We explain it a different way.
        </p>
    </div>
    """, unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown("### What do you want to learn today?")
        st.markdown("")
        topic = st.text_input("Topic", placeholder="e.g. Neural Networks, Photosynthesis, Black Holes…",
                              label_visibility="collapsed")
        col1, col2 = st.columns(2)
        with col1:
            difficulty = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])
        with col2:
            tone = st.selectbox("Tone", ["Fun", "Balanced", "Exam-focused"])
        st.markdown("")
        start = st.button("Start Learning →")

    if start:
        if not topic.strip():
            st.warning("Please enter a topic first.")
            return
        if not GEMINI_API_KEY or gemini_client is None:
            st.error("No GEMINI_API_KEY found. Add it to your .env file.")
            return
        st.session_state.update({
            "screen": "learning",
            "topic": topic.strip(),
            "difficulty": difficulty,
            "tone": tone,
            "stage_index": 0,
            "correct": 0,
            "total": 0,
            "lesson": None,
            "phase": "lesson",
            "retry": False,
        })
        st.rerun()


# ── Screen: Learning ──────────────────────────────────────────────────────────
def screen_learning():
    idx = st.session_state.stage_index

    if idx >= len(STAGES):
        st.session_state.screen = "complete"
        st.rerun()
        return

    app_header(show_topic=True)

    st.markdown(f"""
    <div class="score-strip">
        <span class="score-text">Progress — Stage {idx + 1} of {len(STAGES)}</span>
        <span class="score-text">✓ {st.session_state.correct} / {st.session_state.total} correct</span>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<div style='margin-bottom:1.5rem'></div>", unsafe_allow_html=True)

    topic_header()

    # Generate lesson if not loaded
    if st.session_state.lesson is None:
        with st.spinner("✨ Preparing your lesson…"):
            try:
                if st.session_state.retry:
                    lesson = generate_simpler_lesson(
                        st.session_state.topic, STAGES[idx],
                        st.session_state.difficulty, st.session_state.tone,
                    )
                else:
                    lesson = generate_lesson(
                        st.session_state.topic, STAGES[idx],
                        st.session_state.difficulty, st.session_state.tone,
                    )
                st.session_state.lesson = lesson
                st.session_state.phase = "lesson"
            except Exception as e:
                st.error(f"Failed to generate lesson: {e}")
                if st.button("Retry"):
                    st.rerun()
                return

    lesson = st.session_state.lesson

    # ── Phase: Lesson ──────────────────────────────────────────────────────────
    if st.session_state.phase == "lesson":
        with st.container(border=True):
            if st.session_state.retry:
                st.markdown('<div class="retry-banner">🔄 &nbsp; Let me try a completely different angle…</div>',
                            unsafe_allow_html=True)

            st.markdown(f'<div class="stage-pill">{STAGE_ICONS[idx]} &nbsp;{STAGES[idx]}</div>',
                        unsafe_allow_html=True)

            st.markdown(f"""
            <div class="hook-banner">
                <div class="hook-label">⚡ Big Idea</div>
                <div class="hook-text">{lesson["hook"]}</div>
            </div>
            """, unsafe_allow_html=True)

            explanation_html = lesson["explanation"].replace("\n", "<br>")
            st.markdown(f'<div class="lesson-explanation">{explanation_html}</div>',
                        unsafe_allow_html=True)

            st.markdown(f"""
            <div class="example-card">
                <div class="example-label">📍 Real-world Example</div>
                {lesson["example"]}
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<div style='margin-top:1.2rem'></div>", unsafe_allow_html=True)
        if st.button("Got it — test me ✓"):
            st.session_state.phase = "question"
            st.rerun()

    # ── Phase: Question ────────────────────────────────────────────────────────
    elif st.session_state.phase == "question":
        with st.container(border=True):
            st.markdown('<div class="stage-pill">🎯 &nbsp;Quick Check</div>', unsafe_allow_html=True)
            st.markdown(f"**{lesson['question']}**")
            st.markdown("")
            answer = st.radio("Choose your answer:", lesson["options"], label_visibility="collapsed")
            st.markdown("")
            if st.button("Submit Answer →"):
                chosen = answer.strip()[0].upper()
                correct_letter = lesson["answer"].strip()[0].upper()
                st.session_state.total += 1
                st.session_state.last_correct = (chosen == correct_letter)
                st.session_state.answer_explanation = lesson["answer_explanation"]
                if chosen == correct_letter:
                    st.session_state.correct += 1
                st.session_state.phase = "feedback"
                st.rerun()

    # ── Phase: Feedback ────────────────────────────────────────────────────────
    elif st.session_state.phase == "feedback":
        with st.container(border=True):
            if st.session_state.last_correct:
                st.success(f"✅  Correct!  {st.session_state.answer_explanation}")
                st.markdown("")
                is_last = (idx + 1 >= len(STAGES))
                if st.button("See my results →" if is_last else "Next stage →"):
                    st.session_state.stage_index += 1
                    st.session_state.lesson = None
                    st.session_state.retry = False
                    st.session_state.phase = "lesson"
                    if st.session_state.stage_index >= len(STAGES):
                        st.session_state.screen = "complete"
                    st.rerun()
            else:
                st.error(f"❌  Not quite.  {st.session_state.answer_explanation}")
                st.markdown("")
                if st.button("Explain it differently →"):
                    st.session_state.lesson = None
                    st.session_state.retry = True
                    st.session_state.phase = "lesson"
                    st.rerun()


# ── Screen: Complete ──────────────────────────────────────────────────────────
def screen_complete():
    total = st.session_state.total
    correct = st.session_state.correct
    pct = round((correct / total) * 100) if total > 0 else 100

    app_header()
    st.markdown("<div style='margin-bottom:1.5rem'></div>", unsafe_allow_html=True)
    topic_header()

    with st.container(border=True):
        st.markdown(f"""
        <div class="complete-top">
            <span class="complete-emoji">🎉</span>
            <h2>Session Complete!</h2>
            <p style="color:#78716C;font-size:1rem;margin-top:6px">
                You finished all 5 stages of
                <strong style="color:#E8622A">{st.session_state.topic}</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.divider()
        col1, col2, col3 = st.columns(3)
        col1.metric("Score", f"{pct}%")
        col2.metric("Correct", f"{correct}")
        col3.metric("Questions", f"{total}")
        st.divider()

        if pct >= 80:
            st.success("🏆  Excellent! You have a solid understanding of this topic.")
        elif pct >= 60:
            st.info("👍  Good progress. One more pass through the tricky stages will lock it in.")
        else:
            st.warning("🌱  You've made a start — come back tomorrow and it'll feel much easier.")

    st.markdown("<div style='margin-top:1.2rem'></div>", unsafe_allow_html=True)
    if st.button("Start a new topic →"):
        reset()
        st.rerun()


# ── Router ────────────────────────────────────────────────────────────────────
if st.session_state.screen == "setup":
    screen_setup()
elif st.session_state.screen == "learning":
    screen_learning()
elif st.session_state.screen == "complete":
    screen_complete()