"""Shared Streamlit styling and helpers (dark navy / blue theme)."""
from __future__ import annotations

import streamlit as st

import config
from . import art

CSS = """
<style>
:root { --navy:#0b1426; --navy2:#111d36; --card:#14213d; --line:#243457; --blue:#3b82f6; --sky:#38bdf8; --text:#e2e8f0; --muted:#94a3b8; }
.stApp { background: radial-gradient(1200px 600px at 10% -10%, #162447 0%, #0b1426 55%); }
section[data-testid="stSidebar"] { background: #0a1122; border-right: 1px solid var(--line); }
h1,h2,h3 { letter-spacing:-0.01em; }
.hero { padding: 28px 32px; border-radius: 18px; border:1px solid var(--line);
  background: linear-gradient(135deg, rgba(59,130,246,.22), rgba(56,189,248,.06) 60%, rgba(20,33,61,.9)); margin-bottom: 18px;}
.hero h1 { margin:0 0 6px 0; font-size: 2.1rem; }
.hero p { margin:0; color: var(--muted); font-size: 1.02rem; }
.card { background: var(--card); border:1px solid var(--line); border-radius:14px; padding:16px 18px; height:100%; }
.card h4 { margin:0 0 6px 0; font-size:1.05rem; }
.card p { margin:0; color:var(--muted); font-size:.92rem; }
.stat { background: var(--card); border:1px solid var(--line); border-radius:14px; padding:14px 18px; text-align:left; }
.stat .v { font-size:1.9rem; font-weight:700; color: var(--sky); line-height:1.1; }
.stat .l { color: var(--muted); font-size:.85rem; }
.pill { display:inline-block; padding:2px 10px; border-radius:999px; font-size:.78rem; margin-right:6px;
  background:rgba(59,130,246,.18); color:#bfdbfe; border:1px solid rgba(59,130,246,.45); }
.pill.green { background:rgba(34,197,94,.15); color:#bbf7d0; border-color:rgba(34,197,94,.4); }
.result { background: var(--card); border:1px solid var(--line); border-left:4px solid var(--blue); border-radius:12px; padding:12px 16px; margin-bottom:6px; }
.result .t { font-weight:600; font-size:1.05rem; }
.result .m { color: var(--muted); font-size:.85rem; margin-top:2px; }
mark { background:#facc15; color:#111827; padding:0 2px; border-radius:3px; }
.src { color: var(--muted); font-size:.82rem; }
div[data-testid="stExpander"] { border:1px solid var(--line); border-radius:12px; background: rgba(20,33,61,.55); }
.hero { display:flex; align-items:center; justify-content:space-between; gap:24px; position:relative; overflow:hidden; }
.hero::after { content:""; position:absolute; inset:0; pointer-events:none;
  background-image: radial-gradient(2px 2px at 20% 30%, #fff8 50%, transparent), radial-gradient(1.5px 1.5px at 60% 70%, #fff6 50%, transparent), radial-gradient(2px 2px at 85% 25%, #fff7 50%, transparent), radial-gradient(1.5px 1.5px at 40% 85%, #fff5 50%, transparent); }
.hero .txt { z-index:1; }
.hero .art-wrap { z-index:1; flex-shrink:0; filter: drop-shadow(0 8px 24px rgba(56,189,248,.35)); }
.art { display:block; margin:0 auto; }
.float { animation: nd-float 4.5s ease-in-out infinite; }
@keyframes nd-float { 0%,100% { transform: translateY(0);} 50% { transform: translateY(-5px);} }
.spin { animation: nd-spin 18s linear infinite; }
@keyframes nd-spin { from { transform: translateX(0);} to { transform: translateX(-120px);} }
.spin-slow { animation: nd-rot 9s linear infinite; }
@keyframes nd-rot { to { transform: rotate(360deg);} }
.pulse { animation: nd-pulse 2.2s ease-in-out infinite; }
@keyframes nd-pulse { 0%,100% { opacity:.55;} 50% { opacity:1;} }
.smoke { animation: nd-smoke 4s ease-in-out infinite; }
@keyframes nd-smoke { 0%,100% { transform: translateY(0); opacity:.9;} 50% { transform: translateY(-4px); opacity:.5;} }
.spark { animation: nd-pulse 1s ease-in-out infinite; }
.flame { transform-origin: 60px 110px; animation: nd-flame 1.4s ease-in-out infinite; }
@keyframes nd-flame { 0%,100% { transform: scale(1,1);} 50% { transform: scale(.96,1.05);} }
.ripple { animation: nd-ripple 2.4s ease-out infinite; transform-origin: 60px 112px; }
@keyframes nd-ripple { from { transform: scale(.6); opacity:1;} to { transform: scale(1.5); opacity:0;} }
.shake { animation: nd-shake .5s linear infinite; }
@keyframes nd-shake { 0%,100% { transform: translateX(0);} 25% { transform: translateX(1.2px);} 75% { transform: translateX(-1.2px);} }
.wave { stroke-dasharray: 6 4; animation: nd-dash 1.2s linear infinite; }
@keyframes nd-dash { to { stroke-dashoffset: -20; } }
.cat-card { background: var(--card); border:1px solid var(--line); border-top:3px solid var(--tint,#3b82f6); border-radius:14px; padding:12px 10px; text-align:center; height:100%; }
.cat-card .nm { font-weight:600; margin-top:4px; font-size:.78rem; overflow-wrap:normal; word-break:normal; }
.cat-card .ct { color: var(--muted); font-size:.85rem; }
.banner { display:flex; align-items:center; gap:18px; padding:14px 20px; margin:6px 0 14px 0; border-radius:16px; border:1px solid var(--line);
  background: linear-gradient(120deg, rgba(59,130,246,.2), rgba(20,33,61,.9) 70%); border-left:5px solid var(--tint,#3b82f6); }
.banner h2 { margin:0; font-size:1.5rem; } .banner p { margin:2px 0 0 0; color: var(--muted); }
</style>
"""


PLOTLY_LAYOUT = dict(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                     font=dict(color="#e2e8f0"), margin=dict(l=10, r=10, t=40, b=10))
PALETTE = ["#3b82f6", "#38bdf8", "#22c55e", "#f59e0b", "#f43f5e"]
CAT_COLORS = dict(zip(config.CATEGORY_NAMES, PALETTE))


def setup(title: str, icon: str):
    st.set_page_config(page_title=f"{title} | Natural Disaster Intelligence Platform", page_icon=icon, layout="wide")
    st.markdown(CSS, unsafe_allow_html=True)
    with st.sidebar:
        st.markdown(f'<div style="text-align:center">{art.globe(84)}</div>', unsafe_allow_html=True)
        st.markdown("### Disaster Intelligence")
        st.caption("Information Retrieval project · 40 documents · 5 disaster types")


def hero(title: str, subtitle: str, art_svg: str | None = None):
    """Banner with an illustration on the right (a globe by default)."""
    art_svg = art_svg if art_svg is not None else art.globe(130)
    st.markdown(f'<div class="hero"><div class="txt"><h1>{title}</h1><p>{subtitle}</p></div>'
                f'<div class="art-wrap">{art_svg}</div></div>', unsafe_allow_html=True)


def stat(col, value, label):
    col.markdown(f'<div class="stat"><div class="v">{value}</div><div class="l">{label}</div></div>', unsafe_allow_html=True)


def card(col, title, text):
    col.markdown(f'<div class="card"><h4>{title}</h4><p>{text}</p></div>', unsafe_allow_html=True)


@st.cache_resource(show_spinner="Loading documents and the vector store (first run downloads the embedding model)...")
def get_engine():
    from src.engine import Engine
    return Engine()


def load_engine_or_stop():
    try:
        return get_engine()
    except FileNotFoundError as e:
        st.error(str(e))
        st.stop()
    except Exception as e:  # keep the UI alive with a readable message
        st.error(f"Could not start the engine: {e}")
        st.stop()

def category_card(col, name: str, count: int):
    tint = art.CATEGORY_TINT.get(name, "#3b82f6")
    col.markdown(f'<div class="cat-card" style="--tint:{tint}">{art.for_category(name, 84)}'
                 f'<div class="nm">{name}</div><div class="ct">{count} documents</div></div>', unsafe_allow_html=True)
