import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ── Page config (must be first Streamlit call) ──────────────────────────────
st.set_page_config(
    page_title="AI Video Assistant",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ───────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;700;800&display=swap');
    @import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');

    /* Root palette */
    :root {
        --bg:        #0a0e1a;
        --surface:   #111827;
        --border:    #1f2937;
        --accent:    #10b981;       /* emerald */
        --accent2:   #3b82f6;       /* blue */
        --accent3:   #8b5cf6;       /* purple */
        --warn:      #f59e0b;
        --danger:    #ef4444;
        --text:      #f3f4f6;
        --muted:     #6b7280;
        --radius:    16px;
    }

    /* ── Base resets ── */
    html, body, [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, var(--bg) 0%, #0f1623 100%);
        color: var(--text) !important;
        font-family: 'Syne', sans-serif !important;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, var(--surface) 0%, #0d1117 100%);
        border-right: 1px solid rgba(59, 130, 246, 0.2);
    }

    /* ── Hide default Streamlit chrome ── */
    #MainMenu, footer, header { visibility: hidden; }

    /* ── Animations ── */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes slideInRight {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    @keyframes shimmer {
        0% { background-position: -1000px 0; }
        100% { background-position: 1000px 0; }
    }
    @keyframes glow {
        0%, 100% { box-shadow: 0 0 8px rgba(16, 185, 129, 0.3); }
        50% { box-shadow: 0 0 16px rgba(16, 185, 129, 0.6); }
    }

    /* ── Typography ── */
    h1, h2, h3 { 
        font-family: 'Syne', sans-serif !important; 
        letter-spacing: -0.03em;
        animation: fadeInUp 0.6s ease-out;
    }

    /* ── Hero banner ── */
    .hero {
        background: linear-gradient(135deg, #1a3a2a 0%, #0f2a1f 50%, #1a1f3a 100%);
        border: 1px solid rgba(16, 185, 129, 0.3);
        border-radius: var(--radius);
        padding: 3rem 2rem;
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
        animation: fadeInUp 0.8s ease-out;
    }
    .hero::before {
        content: '';
        position: absolute;
        top: -60px; right: -60px;
        width: 300px; height: 300px;
        background: radial-gradient(circle, rgba(16, 185, 129, 0.2) 0%, transparent 70%);
        border-radius: 50%;
        animation: glow 3s ease-in-out infinite;
    }
    .hero::after {
        content: '';
        position: absolute;
        bottom: -40px; left: -40px;
        width: 200px; height: 200px;
        background: radial-gradient(circle, rgba(59, 130, 246, 0.15) 0%, transparent 70%);
        border-radius: 50%;
    }
    .hero-title {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(90deg, #10b981, #3b82f6, #8b5cf6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0 0 0.5rem;
        position: relative;
        z-index: 1;
    }
    .hero-sub {
        color: var(--muted);
        font-family: 'Space Mono', monospace;
        font-size: 0.95rem;
        margin: 0;
        position: relative;
        z-index: 1;
    }

    /* ── Card wrapper ── */
    .card {
        background: linear-gradient(135deg, var(--surface) 0%, rgba(16, 185, 129, 0.03) 100%);
        border: 1px solid rgba(16, 185, 129, 0.2);
        border-radius: var(--radius);
        padding: 1.6rem;
        margin-bottom: 1.2rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        animation: fadeInUp 0.6s ease-out;
        position: relative;
        overflow: hidden;
    }
    .card::before {
        content: '';
        position: absolute;
        top: 0; left: -100%;
        width: 100%; height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.05), transparent);
        transition: left 0.5s ease;
        pointer-events: none;
    }
    .card:hover {
        border-color: rgba(16, 185, 129, 0.4);
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.05) 0%, rgba(16, 185, 129, 0.08) 100%);
        transform: translateY(-2px);
        box-shadow: 0 10px 30px rgba(16, 185, 129, 0.15);
    }
    .card:hover::before {
        left: 100%;
    }
    .card-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.8rem;
        font-weight: 700;
        font-size: 1.05rem;
        margin-bottom: 1rem;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        color: var(--accent);
        position: relative;
        z-index: 1;
    }
    .card-copy-btn {
        width: 28px;
        height: 28px;
        border: none;
        background: rgba(16, 185, 129, 0.15);
        color: var(--accent);
        border-radius: 6px;
        cursor: pointer;
        font-size: 0.75rem;
        transition: all 0.2s;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .card-copy-btn:hover {
        background: rgba(16, 185, 129, 0.3);
        transform: scale(1.1);
    }

    /* ── Transcript box ── */
    .transcript-box {
        background: rgba(10, 12, 17, 0.6);
        border: 1px solid rgba(16, 185, 129, 0.15);
        border-radius: 8px;
        padding: 1.2rem;
        font-family: 'Space Mono', monospace;
        font-size: 0.8rem;
        line-height: 1.8;
        max-height: 400px;
        overflow-y: auto;
        color: #a0aec0;
        white-space: pre-wrap;
        animation: fadeInUp 0.6s ease-out 0.2s both;
    }
    .transcript-box::-webkit-scrollbar { width: 6px; }
    .transcript-box::-webkit-scrollbar-track { background: transparent; }
    .transcript-box::-webkit-scrollbar-thumb { 
        background: rgba(16, 185, 129, 0.3); 
        border-radius: 3px;
        transition: all 0.2s;
    }
    .transcript-box::-webkit-scrollbar-thumb:hover { 
        background: rgba(16, 185, 129, 0.5);
    }

    /* ── Pill badges ── */
    .pill {
        display: inline-block;
        padding: 0.35rem 0.9rem;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 700;
        font-family: 'Space Mono', monospace;
        letter-spacing: 0.06em;
        margin: 0.3rem 0.3rem 0 0;
        transition: all 0.2s;
        cursor: default;
    }
    .pill:hover { transform: translateY(-2px); }
    .pill-green  { background: rgba(16, 185, 129, 0.15); color: #10b981; border: 1px solid rgba(16, 185, 129, 0.4); }
    .pill-blue   { background: rgba(59, 130, 246, 0.15); color: #3b82f6; border: 1px solid rgba(59, 130, 246, 0.4); }
    .pill-yellow { background: rgba(245, 158, 11, 0.15); color: #f59e0b; border: 1px solid rgba(245, 158, 11, 0.4); }
    .pill-red    { background: rgba(239, 68, 68, 0.15); color: #ef4444; border: 1px solid rgba(239, 68, 68, 0.4); }
    .pill-purple { background: rgba(139, 92, 246, 0.15); color: #8b5cf6; border: 1px solid rgba(139, 92, 246, 0.4); }

    /* ── List items ── */
    .item-list { list-style: none; padding: 0; margin: 0; }
    .item-list li {
        padding: 0.7rem 1rem;
        border-left: 3px solid var(--accent);
        margin-bottom: 0.6rem;
        font-size: 0.9rem;
        line-height: 1.6;
        color: #e5e7eb;
        transition: all 0.2s;
        background: rgba(16, 185, 129, 0.03);
        border-radius: 0 4px 4px 0;
        animation: slideInRight 0.4s ease-out;
    }
    .item-list li:hover { 
        border-left-color: var(--accent2);
        background: rgba(59, 130, 246, 0.05);
        transform: translateX(4px);
    }

    /* ── Chat bubbles ── */
    .chat-user {
        display: flex;
        justify-content: flex-end;
        margin-bottom: 1rem;
        animation: slideInRight 0.3s ease-out;
    }
    .chat-user .bubble {
        background: linear-gradient(135deg, #1a3a2a, #0f2a1f);
        border: 1px solid rgba(16, 185, 129, 0.3);
        color: #10b981;
        border-radius: 16px 16px 4px 16px;
        padding: 0.9rem 1.3rem;
        max-width: 75%;
        font-size: 0.9rem;
        line-height: 1.6;
        transition: all 0.2s;
    }
    .chat-user .bubble:hover {
        background: linear-gradient(135deg, #1f4a35, #132f28);
        border-color: rgba(16, 185, 129, 0.5);
    }
    .chat-bot {
        display: flex;
        justify-content: flex-start;
        margin-bottom: 1rem;
        animation: slideInRight 0.3s ease-out;
    }
    .chat-bot .bubble {
        background: linear-gradient(135deg, var(--surface), rgba(59, 130, 246, 0.05));
        border: 1px solid rgba(59, 130, 246, 0.2);
        color: #e5e7eb;
        border-radius: 16px 16px 16px 4px;
        padding: 0.9rem 1.3rem;
        max-width: 75%;
        font-size: 0.9rem;
        line-height: 1.6;
        transition: all 0.2s;
    }
    .chat-bot .bubble:hover {
        background: linear-gradient(135deg, rgba(17, 24, 39, 0.8), rgba(59, 130, 246, 0.08));
        border-color: rgba(59, 130, 246, 0.4);
    }
    .avatar {
        width: 36px; height: 36px;
        border-radius: 50%;
        display: flex; align-items: center; justify-content: center;
        font-size: 1.1rem;
        flex-shrink: 0;
        margin: 0 0.7rem;
        transition: all 0.2s;
    }
    .avatar-bot { 
        background: linear-gradient(135deg, var(--accent), var(--accent2));
        box-shadow: 0 4px 12px rgba(16, 185, 129, 0.25);
    }
    .avatar:hover { transform: scale(1.1); }

    /* ── Step tracker ── */
    .step-row {
        display: flex;
        align-items: center;
        gap: 0.8rem;
        padding: 0.6rem 0;
        font-size: 0.88rem;
        animation: fadeInUp 0.4s ease-out;
    }
    .step-dot {
        width: 12px; height: 12px;
        border-radius: 50%;
        flex-shrink: 0;
        transition: all 0.2s;
    }
    .dot-done    { background: var(--accent); box-shadow: 0 0 8px rgba(16, 185, 129, 0.5); }
    .dot-running { 
        background: var(--warn); 
        box-shadow: 0 0 12px rgba(245, 158, 11, 0.6); 
        animation: pulse 1s infinite, glow 2s ease-in-out infinite;
    }
    .dot-pending { background: var(--border); opacity: 0.5; }

    /* ── Inputs ── */
    [data-testid="stTextInput"] input,
    [data-testid="stSelectbox"] div[data-baseweb="select"],
    [data-testid="stChatInputContainer"] input {
        background: rgba(16, 24, 39, 0.8) !important;
        border: 1px solid rgba(16, 185, 129, 0.2) !important;
        color: var(--text) !important;
        border-radius: 10px !important;
        font-family: 'Space Mono', monospace !important;
        font-size: 0.88rem !important;
        transition: all 0.2s !important;
    }
    [data-testid="stTextInput"] input:focus,
    [data-testid="stSelectbox"] div[data-baseweb="select"]:focus-within,
    [data-testid="stChatInputContainer"] input:focus {
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.2) !important;
    }

    /* ── Buttons ── */
    [data-testid="stButton"] > button {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(16, 185, 129, 0.1)) !important;
        border: 1.5px solid var(--accent) !important;
        color: var(--accent) !important;
        border-radius: 10px !important;
        font-family: 'Syne', sans-serif !important;
        font-weight: 700 !important;
        letter-spacing: 0.05em !important;
        transition: all 0.3s !important;
        position: relative;
        overflow: hidden;
    }
    [data-testid="stButton"] > button::before {
        content: '';
        position: absolute;
        top: 0; left: -100%;
        width: 100%; height: 100%;
        background: rgba(16, 185, 129, 0.15);
        transition: left 0.3s;
        z-index: -1;
    }
    [data-testid="stButton"] > button:hover {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.3), rgba(16, 185, 129, 0.2)) !important;
        box-shadow: 0 8px 20px rgba(16, 185, 129, 0.3) !important;
        transform: translateY(-2px);
    }
    [data-testid="stButton"] > button:active {
        transform: translateY(0);
    }

    /* ── Download button ── */
    [data-testid="stDownloadButton"] > button {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.2), rgba(59, 130, 246, 0.1)) !important;
        border: 1.5px solid var(--accent2) !important;
        color: var(--accent2) !important;
        border-radius: 10px !important;
    }
    [data-testid="stDownloadButton"] > button:hover {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.3), rgba(59, 130, 246, 0.2)) !important;
        box-shadow: 0 8px 20px rgba(59, 130, 246, 0.3) !important;
    }

    /* ── Tabs ── */
    [data-baseweb="tab-list"] { background: transparent !important; gap: 0.5rem; }
    [data-baseweb="tab"] {
        background: transparent !important;
        border-radius: 10px 10px 0 0 !important;
        color: var(--muted) !important;
        font-family: 'Syne', sans-serif !important;
        font-weight: 600 !important;
        border: 1px solid rgba(16, 185, 129, 0.15) !important;
        border-bottom: none !important;
        transition: all 0.2s !important;
    }
    [data-baseweb="tab"]:hover {
        border-color: rgba(16, 185, 129, 0.3) !important;
        background: rgba(16, 185, 129, 0.05) !important;
    }
    [aria-selected="true"][data-baseweb="tab"] {
        color: var(--accent) !important;
        border-color: var(--accent) !important;
        background: rgba(16, 185, 129, 0.1) !important;
    }
    [data-baseweb="tab-panel"] {
        background: var(--surface) !important;
        border: 1px solid rgba(16, 185, 129, 0.2) !important;
        border-radius: 0 var(--radius) var(--radius) var(--radius) !important;
        padding: 1.5rem !important;
    }

    /* ── Progress bar ── */
    [data-testid="stProgress"] > div > div > div {
        background: linear-gradient(90deg, var(--accent), var(--accent2)) !important;
    }

    /* ── Divider ── */
    hr { border-color: rgba(16, 185, 129, 0.15) !important; }

    /* ── Metric tiles ── */
    .metric-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; margin-bottom: 1.5rem; }
    .metric-tile {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.08), rgba(59, 130, 246, 0.05));
        border: 1px solid rgba(16, 185, 129, 0.2);
        border-radius: var(--radius);
        padding: 1.3rem;
        text-align: center;
        transition: all 0.3s;
        animation: fadeInUp 0.6s ease-out;
    }
    .metric-tile:hover {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.12), rgba(59, 130, 246, 0.08));
        border-color: rgba(16, 185, 129, 0.4);
        transform: translateY(-4px);
        box-shadow: 0 12px 24px rgba(16, 185, 129, 0.15);
    }
    .metric-value { font-size: 1.8rem; font-weight: 800; color: var(--accent); animation: slideInRight 0.5s ease-out 0.1s both; }
    .metric-label { font-size: 0.75rem; color: var(--muted); font-family: 'Space Mono', monospace; text-transform: uppercase; letter-spacing: 0.1em; margin-top: 0.4rem; }

    /* ── Empty state ── */
    .feature-card {
        animation: fadeInUp 0.6s ease-out;
    }
    .feature-card:nth-child(2) { animation-delay: 0.1s; }
    .feature-card:nth-child(3) { animation-delay: 0.2s; }

    /* ── Spinner ── */
    @keyframes spinner {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Session state defaults ───────────────────────────────────────────────────
for key, default in {
    "result": None,
    "chat_history": [],
    "processing": False,
    "pipeline_step": -1,
    "show_settings": False,
    "theme_mode": "dark",
}.items():
    if key not in st.session_state:
        st.session_state[key] = default


# ── Helper: render step tracker ─────────────────────────────────────────────
PIPELINE_STEPS = [
    ("🎙️", "Processing audio/video chunks"),
    ("✍️", "Transcribing content"),
    ("🏷️", "Generating title"),
    ("📋", "Summarising"),
    ("✅", "Extracting action items"),
    ("🔑", "Identifying key decisions"),
    ("❓", "Surfacing open questions"),
    ("🔗", "Building RAG chain"),
]

def render_steps(current: int):
    html = ""
    for i, (icon, label) in enumerate(PIPELINE_STEPS):
        if i < current:
            dot_cls, color = "dot-done", "#6ee7b7"
        elif i == current:
            dot_cls, color = "dot-running", "#fbbf24"
        else:
            dot_cls, color = "dot-pending", "#334155"
        html += (
            f'<div class="step-row">'
            f'  <div class="step-dot {dot_cls}"></div>'
            f'  <span style="color:{color}">{icon} {label}</span>'
            f'</div>'
        )
    st.markdown(html, unsafe_allow_html=True)


# ── Helper: parse bullet lists from LLM output ──────────────────────────────
def parse_list_items(text: str) -> list[str]:
    lines = []
    for line in text.splitlines():
        line = line.strip().lstrip("-•*·0123456789). ").strip()
        if line:
            lines.append(line)
    return lines


# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    # Enhanced header
    st.markdown(
        '<div style="font-family:Syne,sans-serif;font-size:1.3rem;'
        'font-weight:800;background:linear-gradient(90deg,#10b981,#3b82f6);'
        '-webkit-background-clip:text;-webkit-text-fill-color:transparent;'
        'letter-spacing:-.05em;margin-bottom:0.3rem">⬡ AI Assistant</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div style="font-family:Space Mono,monospace;font-size:.65rem;'
        'color:#6b7280;letter-spacing:.15em;text-transform:uppercase;'
        'margin-bottom:1.5rem">Meet • Transcribe • Analyze</div>',
        unsafe_allow_html=True,
    )

    # Settings toggle
    col_settings, col_info = st.columns([1, 1])
    with col_settings:
        if st.button("⚙️", help="Settings", use_container_width=True):
            st.session_state.show_settings = not st.session_state.show_settings
    with col_info:
        st.markdown('<div style="text-align:center;color:#6b7280;font-size:.9rem">ℹ️</div>', unsafe_allow_html=True)

    # Settings panel (collapsible)
    if st.session_state.show_settings:
        with st.expander("🎨 Appearance", expanded=True):
            st.markdown("**Theme**: Dark (Optimized for less eye strain)")
        with st.expander("⚡ Performance", expanded=False):
            st.markdown("- Fast async processing\n- Lazy module loading\n- Optimized CSS rendering")
        with st.expander("📖 Help", expanded=False):
            st.markdown(
                "1. **Paste** a YouTube URL or local file path\n"
                "2. **Click** Run Pipeline\n"
                "3. **Review** analysis, transcript & chat"
            )

    st.markdown("---")

    st.markdown(
        '<div style="font-family:Syne,sans-serif;font-size:.95rem;'
        'font-weight:700;text-transform:uppercase;letter-spacing:.08em;'
        'color:#10b981;margin-bottom:.8rem">🎬 Input Source</div>',
        unsafe_allow_html=True,
    )
    source = st.text_input(
        "URL or file path",
        placeholder="https://youtube.com/watch?v=... or /path/to/file.mp4",
        label_visibility="collapsed",
    )

    st.markdown(
        '<div style="font-family:Syne,sans-serif;font-size:.95rem;'
        'font-weight:700;text-transform:uppercase;letter-spacing:.08em;'
        'color:#10b981;margin-top:1.2rem;margin-bottom:.8rem">🌐 Language</div>',
        unsafe_allow_html=True,
    )
    language = st.selectbox(
        "Language",
        [
            "english",
            "hinglish (hindi+english)",
            "tenglish (telugu+english)",
            "tamlish (tamil+english)",
            "kannada+english",
            "malayalam+english",
            "marathi+english",
            "bengali+english",
        ],
        label_visibility="collapsed",
    )

    st.markdown("---")
    
    # Primary action button with enhanced styling
    col1, col2 = st.columns([3, 1])
    with col1:
        run_btn = st.button("▶ Run Pipeline", use_container_width=True, key="run_pipeline")
    with col2:
        if st.button("🔄", help="Reset", use_container_width=True, key="reset_btn"):
            st.session_state.result = None
            st.session_state.chat_history = []
            st.session_state.pipeline_step = -1
            st.rerun()

    # Results summary
    if st.session_state.result:
        st.markdown("---")
        st.markdown(
            '<div class="pill pill-green" style="width:100%;text-align:center;padding:.5rem">✓ Complete</div>',
            unsafe_allow_html=True,
        )
        res = st.session_state.result
        words = len(res["transcript"].split())
        items = len(parse_list_items(res["action_items"]))
        
        # Animated metric display
        st.markdown(
            f'<div class="metric-grid" style="margin-top:1rem;grid-template-columns:1fr 1fr;gap:.6rem">'
            f'  <div class="metric-tile"><div class="metric-value">{words:,}</div><div class="metric-label">Words</div></div>'
            f'  <div class="metric-tile"><div class="metric-value">{items}</div><div class="metric-label">Actions</div></div>'
            f'  <div class="metric-tile"><div class="metric-value">{len(st.session_state.chat_history)//2}</div><div class="metric-label">Q&As</div></div>'
            f'  <div class="metric-tile"><div class="metric-value">100%</div><div class="metric-label">Done</div></div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.markdown(
        '<p style="font-family:Space Mono,monospace;font-size:.65rem;'
        'color:#4b5563;margin-top:1.5rem;text-align:center;line-height:1.5">'
        '✨ Powered by\nWhisper · LangChain · RAG · Streamlit</p>',
        unsafe_allow_html=True,
    )


# ── Main area ────────────────────────────────────────────────────────────────
st.markdown(
    '<div class="hero">'
    '  <div class="hero-title">🎬 AI Video Assistant</div>'
    '  <p class="hero-sub">Smart transcription • Deep analysis • Intelligent chat</p>'
    '</div>',
    unsafe_allow_html=True,
)

# ── Pipeline execution ────────────────────────────────────────────────────────
if run_btn:
    if not source.strip():
        st.error("⚠️ Please enter a YouTube URL or local file path in the sidebar.")
    else:
        # Lazy imports so the UI stays snappy before clicking Run
        from utils.audio_processor import process_input
        from core.transcriber import transcribe_all
        from core.summarize import summarize, generate_title
        from core.extractor import extract_action_items, extract_key_decisions, extract_questions
        from core.rag_engine import build_rag_chain

        st.session_state.result = None
        st.session_state.chat_history = []

        progress_placeholder = st.empty()

        def update_step(step: int):
            st.session_state.pipeline_step = step
            with progress_placeholder.container():
                st.markdown(
                    '<div class="card" style="border-color:rgba(16, 185, 129, 0.4)"><div class="card-header">⚙ Pipeline Progress</div>',
                    unsafe_allow_html=True,
                )
                render_steps(step)
                bar_val = step / (len(PIPELINE_STEPS) - 1)
                st.progress(bar_val)
                # Completion percentage
                pct = int((step / (len(PIPELINE_STEPS) - 1)) * 100)
                st.markdown(
                    f'<div style="text-align:center;font-size:.85rem;color:#6b7280;margin-top:.5rem">{pct}% Complete</div>',
                    unsafe_allow_html=True,
                )
                st.markdown('</div>', unsafe_allow_html=True)

        try:
            update_step(0)
            chunks = process_input(source)

            update_step(1)
            transcript = transcribe_all(chunks, language)

            update_step(2)
            title = generate_title(transcript)

            update_step(3)
            summary = summarize(transcript)

            update_step(4)
            action_items = extract_action_items(transcript)

            update_step(5)
            decisions = extract_key_decisions(transcript)

            update_step(6)
            questions = extract_questions(transcript)

            update_step(7)
            rag_chain = build_rag_chain(transcript)

            st.session_state.result = {
                "title": title,
                "transcript": transcript,
                "summary": summary,
                "action_items": action_items,
                "key_decisions": decisions,
                "open_questions": questions,
                "rag_chain": rag_chain,
            }
            progress_placeholder.empty()
            st.rerun()

        except Exception as exc:
            progress_placeholder.empty()
            st.error(f"❌ Pipeline error: {exc}")


# ── Results display ───────────────────────────────────────────────────────────
if st.session_state.result:
    res = st.session_state.result

    # Title banner with copy functionality
    st.markdown(
        f'<div class="card" style="border-color:rgba(16, 185, 129, 0.4);background:linear-gradient(135deg,rgba(16,185,129,.08),rgba(16,185,129,.04))">'
        f'  <div class="card-header">'
        f'    <span>📌 Meeting Title</span>'
        f'    <button class="card-copy-btn" onclick="navigator.clipboard.writeText(\'{res["title"]}\');alert(\'Copied!\')">📋</button>'
        f'  </div>'
        f'  <div style="font-size:1.5rem;font-weight:800;letter-spacing:-.02em;color:#10b981">{res["title"]}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # Tabs: Analysis | Transcript | Chat
    tab_analysis, tab_transcript, tab_chat = st.tabs(
        ["📊 Analysis", "📄 Transcript", "💬 Chat with Meeting"]
    )

    # ── Analysis tab ──────────────────────────────────────────────────────────
    with tab_analysis:
        col_left, col_right = st.columns([3, 2], gap="large")

        with col_left:
            # Summary with enhanced styling
            st.markdown(
                '<div class="card">'
                '  <div class="card-header" style="justify-content:space-between">'
                '    <span>📋 Summary</span>'
                '    <button class="card-copy-btn" onclick="navigator.clipboard.writeText(document.querySelector(\'.summary-text\').textContent);alert(\'Copied!\')">📋</button>'
                '  </div>'
                f'  <p class="summary-text" style="font-size:.95rem;line-height:1.8;color:#d1d5db;margin:0">{res["summary"]}</p>'
                '</div>',
                unsafe_allow_html=True,
            )

        with col_right:
            # Action items with animations
            items = parse_list_items(res["action_items"])
            items_html = "".join(f"<li>✓ {it}</li>" for it in items) or "<li style='color:#6b7280'>None detected.</li>"
            st.markdown(
                '<div class="card" style="border-color:rgba(16,185,129,.3);background:linear-gradient(135deg,rgba(16,185,129,.05),rgba(16,185,129,.02))">'
                '  <div class="card-header">✅ Action Items</div>'
                f'  <ul class="item-list">{items_html}</ul>'
                '</div>',
                unsafe_allow_html=True,
            )

        col_dec, col_q = st.columns(2, gap="medium")

        with col_dec:
            decisions = parse_list_items(res["key_decisions"])
            dec_html = "".join(f"<li>🔑 {d}</li>" for d in decisions) or "<li style='color:#6b7280'>None detected.</li>"
            st.markdown(
                '<div class="card" style="border-color:rgba(139,92,246,.2)">'
                '  <div class="card-header" style="color:#8b5cf6">🎯 Key Decisions</div>'
                f'  <ul class="item-list">{dec_html}</ul>'
                '</div>',
                unsafe_allow_html=True,
            )

        with col_q:
            questions = parse_list_items(res["open_questions"])
            q_html = "".join(
                f'<li><span class="pill pill-yellow">?</span> {q}</li>'
                for q in questions
            ) or "<li style='color:#6b7280'>None detected.</li>"
            st.markdown(
                '<div class="card" style="border-color:rgba(245,158,11,.2)">'
                '  <div class="card-header" style="color:#f59e0b">❓ Open Questions</div>'
                f'  <ul class="item-list">{q_html}</ul>'
                '</div>',
                unsafe_allow_html=True,
            )

    # ── Transcript tab ────────────────────────────────────────────────────────
    with tab_transcript:
        word_count = len(res["transcript"].split())
        char_count = len(res["transcript"])
        st.markdown(
            f'<div style="display:flex;gap:.6rem;margin-bottom:1rem;flex-wrap:wrap">'
            f'  <span class="pill pill-blue">📊 {word_count:,} words</span>'
            f'  <span class="pill pill-green">📝 {char_count:,} characters</span>'
            f'  <span class="pill pill-purple">⏱️ {word_count//150} min read</span>'
            f'</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="transcript-box">{res["transcript"]}</div>',
            unsafe_allow_html=True,
        )
        
        # Download buttons
        col_down1, col_down2 = st.columns(2)
        with col_down1:
            st.download_button(
                "⬇ Download Transcript",
                data=res["transcript"],
                file_name="transcript.txt",
                mime="text/plain",
                use_container_width=True,
            )
        with col_down2:
            summary_text = f"Title: {res['title']}\n\n{res['summary']}\n\nAction Items:\n{res['action_items']}"
            st.download_button(
                "⬇ Download Summary",
                data=summary_text,
                file_name="summary.txt",
                mime="text/plain",
                use_container_width=True,
            )

    # ── Chat tab ──────────────────────────────────────────────────────────────
    with tab_chat:
        st.markdown(
            '<div style="font-weight:700;font-size:1rem;color:#10b981;margin-bottom:1.2rem">💬 Ask anything about your meeting</div>',
            unsafe_allow_html=True,
        )

        # Render history
        chat_container = st.container()
        with chat_container:
            if not st.session_state.chat_history:
                st.markdown(
                    '<div style="color:#4b5563;font-family:Space Mono,monospace;'
                    'font-size:.85rem;text-align:center;padding:3rem 1rem;'
                    'background:rgba(16,185,129,.03);border:1px solid rgba(16,185,129,.1);'
                    'border-radius:12px">💬 Start by asking a question below</div>',
                    unsafe_allow_html=True,
                )
            for msg in st.session_state.chat_history:
                if msg["role"] == "user":
                    st.markdown(
                        f'<div class="chat-user">'
                        f'  <div class="bubble">{msg["content"]}</div>'
                        f'  <div class="avatar" style="background:rgba(16,185,129,.2);color:#10b981">👤</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )
                else:
                    st.markdown(
                        f'<div class="chat-bot">'
                        f'  <div class="avatar avatar-bot">🤖</div>'
                        f'  <div class="bubble">{msg["content"]}</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )

        st.markdown('<div style="margin:1.5rem 0"></div>', unsafe_allow_html=True)

        # Suggestion chips with better styling
        st.markdown('<div style="font-size:.85rem;color:#6b7280;margin-bottom:.8rem">Quick questions:</div>', unsafe_allow_html=True)
        suggestions = [
            "What were the main decisions?",
            "List all action items",
            "Who is responsible for what?",
            "What questions remain open?",
        ]
        chip_cols = st.columns(len(suggestions))
        for col, sug in zip(chip_cols, suggestions):
            if col.button(sug, use_container_width=True, key=f"chip_{sug}"):
                st.session_state._pending_question = sug

        # Text input
        user_input = st.chat_input("Ask about your meeting…", key="chat_input")

        # Handle pending chip question
        question = user_input or getattr(st.session_state, "_pending_question", None)
        if hasattr(st.session_state, "_pending_question"):
            del st.session_state._pending_question

        if question:
            from core.rag_engine import ask_question

            st.session_state.chat_history.append({"role": "user", "content": question})
            with st.spinner("🤖 Thinking…"):
                try:
                    answer = ask_question(res["rag_chain"], question)
                except Exception as exc:
                    answer = f"⚠️ Error: {exc}"
            st.session_state.chat_history.append({"role": "assistant", "content": answer})
            st.rerun()

# ── Empty state ───────────────────────────────────────────────────────────────
elif not run_btn:
    # Header
    st.markdown(
        '<div style="text-align:center;margin:2rem 0">'
        '<p style="font-size:1.1rem;color:#d1d5db;margin:0">🚀 Get Started in 3 Steps</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3, gap="medium")
    for col, num, icon, title, desc in [
        (col1, "1", "🎙️", "Paste Source", "YouTube URLs, MP4, MP3, WAV — any audio/video format."),
        (col2, "2", "⚡", "Run Pipeline", "Click Run to instantly process and analyze your content."),
        (col3, "3", "💬", "Chat & Export", "Ask questions and download transcripts & summaries."),
    ]:
        col.markdown(
            f'<div class="card feature-card" style="text-align:center;padding:2.5rem 1.5rem;height:100%;display:flex;flex-direction:column;justify-content:center">'
            f'  <div style="font-size:2.5rem;margin-bottom:.8rem">{icon}</div>'
            f'  <div style="display:inline-block;width:32px;height:32px;background:linear-gradient(135deg,#10b981,#3b82f6);'
            f'border-radius:50%;display:flex;align-items:center;justify-content:center;color:white;font-weight:800;margin:0 auto .8rem">{num}</div>'
            f'  <div style="font-weight:700;font-size:1.1rem;margin-bottom:.6rem;color:#10b981">{title}</div>'
            f'  <div style="font-size:.9rem;color:#9ca3af;line-height:1.7">{desc}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
    
    st.markdown(
        '<div style="text-align:center;margin-top:2rem;padding:1.5rem;background:rgba(16,185,129,.05);border:1px solid rgba(16,185,129,.15);border-radius:12px">'
        '<p style="color:#6b7280;margin:0;font-size:.9rem">👈 Paste your source in the sidebar and click <strong>Run Pipeline</strong> to begin</p>'
        '</div>',
        unsafe_allow_html=True,
    )