import streamlit as st
import requests
from views.flashcards import render_flashcards_page
from views.statistics import render_statistics_page

BASE_URL = "http://127.0.0.1:8000/api"

st.set_page_config(
    page_title="FlipMind",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed", 
)

st.markdown("""
<script src="https://cdn.tailwindcss.com"></script>
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;500;600;700&family=DM+Sans:wght@400;500&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #F0EDE8; }

[data-testid="stHeader"] { display: none !important; }
div[data-testid="stToolbar"] { display: none !important; }
.block-container { padding-top: 2rem !important; padding-bottom: 3rem !important; }

.fm-header {
    background: linear-gradient(135deg, #6D28D9 0%, #4F46E5 50%, #3B82F6 100%);
    border-radius: 20px;
    padding: 28px 36px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 1.5rem;
    box-shadow: 0 10px 25px -5px rgba(79, 70, 229, 0.15);
}
.fm-logo { font-family:'Sora',sans-serif; font-weight:800; font-size:1.5rem; color:#ffffff; letter-spacing:-0.5px; margin-bottom:4px; }
.fm-tagline { font-size:0.85rem; color:rgba(255,255,255,0.65); }
.fm-counter { background:rgba(255,255,255,0.18); border-radius:14px; padding:10px 24px; text-align:center; min-width:110px; }
.fm-counter-num { font-family:'Sora',sans-serif; font-weight:800; font-size:1.6rem; color:#ffffff; line-height:1; }
.fm-counter-label { font-size:0.65rem; color:rgba(255,255,255,0.7); letter-spacing:1px; font-weight:600; margin-top:2px; }

.fm-section { font-family:'Sora',sans-serif; font-weight:600; font-size:1.3rem; color:#1A1612; }
.fm-panel { background:#FFFDF9; border:1.5px solid #E2D9CC; border-radius:16px; padding:24px 22px; margin-bottom:1.2rem; }

.nav-tabs-container {
    background: transparent !important;
    border-bottom: 1.5px solid #E2D9CC !important;
    border-radius: 0px !important;
    padding: 0px 0px 12px 0px !important;
    display: flex;
    gap: 8px;
    margin-bottom: 2rem;
    box-shadow: none !important;
}

div[data-testid="stHorizontalBlock"].tab-row-container div[data-testid="stBlock"] button {
    border-radius: 12px !important;
    font-family: 'Sora', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    padding: 0.6rem 0 !important;
    transition: all 0.25s ease !important;
}

.fm-metric-card {
    background: #FFFDF9;
    border: 1.5px solid #E2D9CC;
    border-radius: 16px;
    padding: 20px;
    display: flex;
    align-items: center;
    gap: 16px;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.02);
}
.fm-metric-icon { width: 48px; height: 48px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 1.4rem; }
.fm-metric-label { font-size: 0.78rem; font-weight: 600; color: #8A7F72; text-transform: uppercase; letter-spacing: 0.5px; }
.fm-metric-val { font-family: 'Sora', sans-serif; font-weight: 700; font-size: 1.6rem; color: #1A1612; line-height: 1.2; }

.fm-flip-scene { perspective: 1000px; width: 100%; height: 190px; margin-bottom: 12px; }
.fm-flip-inner { position: relative; width: 100%; height: 100%; transform-style: preserve-3d; transition: transform 0.6s cubic-bezier(0.4, 0, 0.2, 1); }
.fm-flip-inner.is-flipped { transform: rotateY(180deg); }
.fm-flip-scene:hover .fm-flip-inner:not(.is-flipped) { transform: rotateY(12deg); }
.fm-flip-front, .fm-flip-back { position: absolute; width: 100%; height: 100%; border-radius: 20px; backface-visibility: hidden; -webkit-backface-visibility: hidden; display: flex; flex-direction: column; justify-content: space-between; padding: 22px; box-sizing: border-box; box-shadow: 0 10px 20px -5px rgba(26, 22, 18, 0.04); }
.fm-flip-front { background: #FFFDF9; border: 1.5px solid #E2D9CC; }
.fm-flip-front.active-front { border: 2px solid #E8A045; }
.fm-flip-back { background: #1A1612; border: 1.5px solid #1A1612; transform: rotateY(180deg); }
.fm-card-term { font-family:'Sora',sans-serif; font-weight:700; font-size:1.4rem; color:#1A1612; }
.fm-card-badge { background:#F0EDE8; color:#8A7F72; font-size:0.7rem; border-radius:20px; padding:3px 10px; font-weight:600; }
.fm-card-hint { font-size:0.72rem; color:#B0A89E; }
.fm-back-term { font-family:'Sora',sans-serif; font-weight:600; font-size:0.9rem; color:#E8A045; margin-bottom:4px; }
.fm-back-def { font-size:0.85rem; color:#D6CFC4; line-height:1.5; overflow-y:auto; height:110px; padding-right:4px; }

.fm-score-bar-wrap { background:#E2D9CC; border-radius:99px; height:8px; margin:8px 0; }
.fm-score-bar { height:8px; border-radius:99px; }
.chip-sesuai { background:#D1EDDB; color:#1A6633; border-radius:99px; padding:4px 14px; font-weight:600; font-size:0.8rem; }
.chip-cukup  { background:#FDE8C0; color:#8A5600; border-radius:99px; padding:4px 14px; font-weight:600; font-size:0.8rem; }
.chip-belum  { background:#FAD4D4; color:#8A1A1A; border-radius:99px; padding:4px 14px; font-weight:600; font-size:0.8rem; }
.fm-def-box { background:#F5F0E8; border-left:4px solid #E8A045; border-radius:0 10px 10px 0; padding:12px 14px; font-size:0.85rem; color:#3D3530; line-height:1.5; margin-top:6px; margin-bottom: 24px; }
.fm-def-label { font-size:0.7rem; font-weight:600; color:#8A7F72; text-transform:uppercase; margin-bottom:2px; }

div[data-testid="stHorizontalBlock"]:not(.tab-row-container) div[data-testid="stBlock"] button { border-radius: 12px !important; border: 1.5px solid #E2D9CC !important; background-color: #FFFDF9 !important; font-size: 1.1rem !important; padding: 0.4rem 0 !important; transition: all 0.2s ease; }
div[data-testid="stHorizontalBlock"]:not(.tab-row-container) div[data-testid="stBlock"] button:hover { background-color: #F5F0E8 !important; border-color: #B0A89E !important; transform: translateY(-1px); }

div[data-testid="stTextInput"] > div, div[data-testid="stTextArea"] > div { border: 1.5px solid #D6CCC0 !important; border-radius: 12px !important; background-color: #FAFAF7 !important; box-shadow: none !important; }
div[data-testid="stTextInput"] > div:focus-within, div[data-testid="stTextArea"] > div:focus-within { border-color: #E8A045 !important; box-shadow: 0 0 0 3px rgba(232,160,69,0.15) !important; }
div[data-testid="stTextInput"] input, div[data-testid="stTextArea"] textarea { background: transparent !important; border: none !important; box-shadow: none !important; outline: none !important; }
</style>
""", unsafe_allow_html=True)

try:
    cards_list = requests.get(f"{BASE_URL}/flashcards").json()
    stats_data = requests.get(f"{BASE_URL}/stats").json()
except:
    st.error("Gagal terhubung ke Backend FastAPI. Pastikan server uvicorn sudah dinyalakan!")
    st.stop()

total_cards = len(cards_list)

if "current_tab" not in st.session_state:
    st.session_state.current_tab = "cards"

st.markdown(f"""
<div class="fm-header">
    <div class="fm-header-left">
        <div class="fm-logo">🧠 FLIPMIND</div>
        <div class="fm-tagline">Interactive Flashcard Learning App</div>
    </div>
    <div class="fm-header-right">
        <div class="fm-counter">
            <div class="fm-counter-num">{total_cards}</div>
            <div class="fm-counter-label">TOTAL FLASHCARD</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="nav-tabs-container">', unsafe_allow_html=True)
t_col1, t_col2 = st.columns(2, gap="small")
st.markdown('<div class="tab-row-container">', unsafe_allow_html=True)
with t_col1:
    type_1 = "primary" if st.session_state.current_tab == "cards" else "secondary"
    if st.button("📁 Koleksi Flashcard", key="tab_cards_btn", use_container_width=True, type=type_1):
        st.session_state.current_tab = "cards"
        st.rerun()
with t_col2:
    type_2 = "primary" if st.session_state.current_tab == "stats" else "secondary"
    if st.button("📊 Statistik Belajar Dashboard", key="tab_stats_btn", use_container_width=True, type=type_2):
        st.session_state.current_tab = "stats"
        st.rerun()
st.markdown('</div></div></div>', unsafe_allow_html=True)

if st.session_state.current_tab == "cards":
    render_flashcards_page(BASE_URL, cards_list)
elif st.session_state.current_tab == "stats":
    render_statistics_page(stats_data, total_cards)