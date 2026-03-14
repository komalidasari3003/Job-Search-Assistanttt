import sys
import asyncio

# Fix Playwright subprocess issue on Windows
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

import streamlit as st
from typing import List
from platforms.naukri_bot import NaukriPlatform
from platforms.linkedin_bot import LinkedInPlatform
from platforms.unstop_bot import UnstopPlatform

# --------------------------------------------------------------------
# Page config
# --------------------------------------------------------------------
st.set_page_config(
    page_title="AI Job Apply Assistant",
    page_icon="⚡",
    layout="wide",
)

# --------------------------------------------------------------------
# Global CSS – Neon chatbot landing style
# --------------------------------------------------------------------
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700;800&display=swap');

/* Base font + remove all white backgrounds */
html, body {
    margin: 0;
    padding: 0;
    background: #050810;
}
html, body, [class*="css"]  {
    font-family: 'Sora', system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif !important;
    color: #E5F0FF !important;
}

/* Main application background (like reference image) */
.stApp {
    background:
      radial-gradient(circle at 0% 0%, rgba(171,255,0,0.18) 0, transparent 40%),
      radial-gradient(circle at 100% 100%, rgba(171,255,0,0.18) 0, transparent 40%),
      #050810;
}

/* Remove Streamlit top/bottom chrome */
#MainMenu, header, footer {visibility: hidden;}

/* Block container – remove white */
.block-container {
    padding-top: 0.6rem;
    background: transparent !important;
}

/* ------------------------------------------------------ */
/* Sidebar styling                                        */
/* ------------------------------------------------------ */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020308 0%, #050810 100%) !important;
    border-right: 1px solid rgba(171,255,0,0.25);
    color: #E5F0FF !important;
}

/* ALL text inside sidebar visible */
section[data-testid="stSidebar"] * {
    color: #E5F0FF !important;
    font-size: 0.9rem;
}

/* Sidebar section labels */
.sidebar-section-title {
    font-size: 0.8rem;
    text-transform: uppercase;
    letter-spacing: 0.16em;
    color: #A9FF3F;
    margin: 0.4rem 0 0.2rem 0;
}

/* Text inputs & textarea */
input, textarea {
    background: #050b14 !important;
    border-radius: 10px !important;
    border: 1px solid rgba(171,255,0,0.35) !important;
    color: #E5F0FF !important;
    font-size: 0.95rem !important;
}
input::placeholder, textarea::placeholder {
    color: #64748b !important;
}

/* Select (Platform dropdown) – remove white */
div[data-baseweb="select"] {
    background: transparent !important;
}
div[data-baseweb="select"] > div {
    background: #050b14 !important;
    border-radius: 10px !important;
    border: 1px solid rgba(171,255,0,0.35) !important;
    color: #E5F0FF !important;
}

/* Password eye icon – make visible */
button[aria-label="Show password"],
button[aria-label="Hide password"] {
    background: transparent !important;
}
button[aria-label="Show password"] svg,
button[aria-label="Hide password"] svg {
    color: #E5F0FF !important;
    fill: #E5F0FF !important;
}

/* Resume textarea slightly taller */
textarea {
    min-height: 220px !important;
}

/* Slider label text */
[data-baseweb="slider"] span {
    font-size: 0.75rem !important;
}

/* ------------------------------------------------------ */
/* Hero section                                           */
/* ------------------------------------------------------ */
.hero-card {
    margin-top: 1.2rem;
    padding: 1.8rem 2rem;
    border-radius: 24px;
    border: 1px solid rgba(171,255,0,0.4);
    background:
      radial-gradient(circle at 0% 0%, rgba(171,255,0,0.22) 0, transparent 55%),
      radial-gradient(circle at 100% 0%, rgba(171,255,0,0.14) 0, transparent 50%),
      #050810;
    box-shadow: 0 0 35px rgba(0,0,0,0.8);
}

.hero-title {
    font-size: 2.4rem;
    font-weight: 800;
    color: #FFFFFF;
    text-shadow: 0 0 20px rgba(171,255,0,0.6);
}

.hero-subtitle {
    margin-top: 0.45rem;
    font-size: 1.0rem;
    color: #cbd5f5;
}

/* Hero pills */
.hero-tag {
    display: inline-block;
    margin-top: 0.7rem;
    margin-right: 0.5rem;
    padding: 0.25rem 0.8rem;
    font-size: 0.8rem;
    border-radius: 999px;
    border: 1px solid rgba(171,255,0,0.5);
    background: rgba(10,16,25,0.9);
    color: #D9FFAA;
}

/* Metric styling */
[data-testid="stMetricValue"] {
    font-size: 1.3rem !important;
    color: #A9FF3F !important;
}
[data-testid="stMetricLabel"] {
    font-size: 0.85rem !important;
    color: #A0AEC0 !important;
}

/* ------------------------------------------------------ */
/* Chat messages                                          */
/* ------------------------------------------------------ */

/* Ensure no white cards around chat */
[data-testid="stVerticalBlock"] > div {
    background: transparent !important;
}

/* Chat message bubbles */
.stChatMessage {
    font-size: 1rem !important;
}

.stChatMessage[data-testid="stChatMessageUser"] > div {
    background: rgba(171,255,0,0.16);
    border: 1px solid rgba(171,255,0,0.55);
    border-radius: 18px;
    padding: 12px 14px;
}

.stChatMessage[data-testid="stChatMessageAssistant"] > div {
    background: linear-gradient(135deg, #050812, #020308);
    border: 1px solid rgba(171,255,0,0.35);
    border-radius: 18px;
    padding: 12px 14px;
}

/* ------------------------------------------------------ */
/* Custom chat bar (we no longer use st.chat_input)       */
/* ------------------------------------------------------ */
.chat-bar-wrapper {
    margin-top: 0.8rem;
    padding: 0.7rem 0.1rem 1rem 0.1rem;
    border-top: 1px solid rgba(171,255,0,0.35);
}

/* Input container in chat bar */
.chat-bar-wrapper div[data-baseweb="input"] > div {
    background: #050b14 !important;
    border-radius: 999px !important;
    border: 1px solid rgba(171,255,0,0.6) !important;
}

/* Text field itself */
.chat-bar-wrapper input {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    color: #E5F0FF !important;
    padding: 0.5rem 0.8rem !important;
    font-size: 0.98rem !important;
}

/* Send button */
.chat-bar-wrapper .stButton > button {
    width: 56px;
    height: 44px;
    border-radius: 999px;
    background: #A9FF3F !important;
    color: #020308 !important;
    font-weight: 700;
    border: none;
    box-shadow: 0 0 14px rgba(171,255,0,0.7);
}
.chat-bar-wrapper .stButton > button:hover {
    background: #c9ff7a !important;
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# --------------------------------------------------------------------
# SIDEBAR
# --------------------------------------------------------------------
with st.sidebar:
    st.markdown("<div class='sidebar-section-title'>Platform Login</div>", unsafe_allow_html=True)
    platform_choice = st.selectbox("Platform", ["naukri", "linkedin", "unstop"])
    email = st.text_input("Email / Username")
    password = st.text_input("Password", type="password")

    st.markdown("<div class='sidebar-section-title'>Filters</div>", unsafe_allow_html=True)
    skills_input = st.text_input("Skills (comma-separated)", "machine learning, data analyst")
    locations_input = st.text_input("Preferred locations", "chennai")
    max_apply = st.slider("Max applications per run", 1, 50, 10)

    st.markdown("<div class='sidebar-section-title'>Resume Summary</div>", unsafe_allow_html=True)
    resume_text = st.text_area("Paste your resume summary")

# Parse skills & locations
skills: List[str] = [s.strip() for s in skills_input.split(",") if s.strip()]
locations: List[str] = [l.strip() for l in locations_input.split(",") if l.strip()]


def get_platform(name: str):
    if name == "naukri":
        return NaukriPlatform(email, password, skills, locations)
    elif name == "linkedin":
        return LinkedInPlatform(email, password, skills, locations)
    else:
        return UnstopPlatform(email, password, skills, locations)


# --------------------------------------------------------------------
# HERO + METRICS
# --------------------------------------------------------------------
st.markdown(
    """
    <div class="hero-card">
        <div class="hero-title">The Future of Your Job Search</div>
        <div class="hero-subtitle">
            Meet your AI job assistant – automatically searching, filtering and applying 
            to roles that match your skills on Naukri, LinkedIn and Unstop.
        </div>
        <div>
            <span class="hero-tag">Playwright Browser Automation</span>
            <span class="hero-tag">AI Skill Matching</span>
            <span class="hero-tag">Smart Filters</span>
            <span class="hero-tag">Auto Apply</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Platform", platform_choice.capitalize())
with col2:
    st.metric("Skills", len(skills))
with col3:
    st.metric("Max Apply", max_apply)

st.markdown("")

# --------------------------------------------------------------------
# CHAT + ACTION (custom chat bar, no st.chat_input)
# --------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Show past messages
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Custom chat input form
st.markdown("<div class='chat-bar-wrapper'>", unsafe_allow_html=True)
with st.form("chat_form", clear_on_submit=True):
    col_inp, col_btn = st.columns([12, 1.5])
    with col_inp:
        user_input = st.text_input(
            label="",
            placeholder="Type a command, e.g. 'Apply ML jobs on Naukri'",
            key="chat_text",
        )
    with col_btn:
        submitted = st.form_submit_button("➤")

st.markdown("</div>", unsafe_allow_html=True)

if submitted and user_input:
    # store user message
    st.session_state["messages"].append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        # Validate inputs
        if not email or not password:
            reply = "⚠️ Please fill in **Email** and **Password** in the sidebar first."
        elif not resume_text.strip():
            reply = "📄 Please paste your **resume summary** in the sidebar so I can match jobs."
        else:
            reply = f"🚀 Starting job search on **{platform_choice.capitalize()}**…"
            st.markdown(reply)

            platform = get_platform(platform_choice)
            results = platform.find_and_apply_jobs(resume_text=resume_text, max_apply=max_apply)

            if not results:
                reply = (
                    f"😕 I didn't find any suitable jobs to apply on **{platform_choice.capitalize()}** "
                    f"with the current filters.\n\n"
                    f"Try:\n"
                    f"- removing some location filters\n"
                    f"- adding broader skills like `software engineer`, `developer`"
                )
            else:
                lines = ["### ✅ Applied Jobs\n"]
                for r in results:
                    status = r.get("status", "unknown")
                    title = r.get("title", "Untitled role")
                    company = r.get("company", "Unknown company")
                    line = f"- **{title}** at **{company}** → `{status}`"
                    if r.get("reason"):
                        line += f" _(reason: {r['reason']})_"
                    lines.append(line)
                reply = "\n".join(lines)

        st.markdown(reply)
        st.session_state["messages"].append({"role": "assistant", "content": reply})
