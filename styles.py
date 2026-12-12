"""Custom CSS. Colours use translucency so they work in both light and dark themes."""

import streamlit as st

CSS = """
<style>
:root {
  --sn-accent: #6366f1;
  --sn-accent-2: #06b6d4;
  --sn-border: rgba(128,128,128,.22);
  --sn-surface: rgba(128,128,128,.07);
}

/* ---------- page frame ---------- */
.block-container { padding-top: 2.6rem; padding-bottom: 1.5rem; max-width: 1640px; }
[data-testid="stSidebar"] .block-container { padding-top: 1rem; }
.stAppDeployButton { display: none; }
[data-testid="stSidebar"] { border-right: 1px solid var(--sn-border); }
[data-testid="stVerticalBlockBorderWrapper"] { border-radius: 16px; }

/* ---------- brand ---------- */
.sn-brand { display:flex; align-items:center; gap:.6rem; margin-bottom:.2rem; }
.sn-logo { width:36px; height:36px; border-radius:11px; display:flex; align-items:center; justify-content:center;
           background: linear-gradient(135deg,var(--sn-accent),var(--sn-accent-2)); color:#fff; font-weight:800;
           font-size:1.05rem; box-shadow:0 4px 14px rgba(99,102,241,.35); }
.sn-brand-name { font-weight:800; font-size:1.2rem; letter-spacing:-.01em; }
.sn-brand-name span { background: linear-gradient(90deg,var(--sn-accent),var(--sn-accent-2));
                      -webkit-background-clip:text; background-clip:text; color:transparent; }

/* ---------- notebook banner ---------- */
.sn-banner { border-radius:18px; padding:18px 24px; margin-bottom:1rem; display:flex; align-items:center;
             justify-content:space-between; gap:1rem; flex-wrap:wrap;
             background: linear-gradient(135deg, rgba(99,102,241,.16), rgba(6,182,212,.12));
             border:1px solid rgba(99,102,241,.28); }
.sn-banner-title { font-size:1.55rem; font-weight:780; line-height:1.2; letter-spacing:-.01em; }
.sn-banner-sub { opacity:.65; font-size:.86rem; margin-top:.2rem; }
.sn-pills { display:flex; gap:.5rem; flex-wrap:wrap; }
.sn-pill { padding:5px 13px; border-radius:999px; font-size:.8rem; font-weight:600;
           background: var(--sn-surface); border:1px solid var(--sn-border); white-space:nowrap; }

/* ---------- panels ---------- */
.sn-panel-title { font-weight:750; font-size:1.05rem; margin:0 0 .5rem 0; display:flex; align-items:center;
                  justify-content:space-between; }
.sn-count { font-size:.72rem; font-weight:700; padding:2px 9px; border-radius:999px;
            background: rgba(99,102,241,.16); color: var(--sn-accent); }
.sn-muted { opacity:.65; font-size:.82rem; }
.sn-empty { text-align:center; padding:2.2rem 1rem; opacity:.85; }
.sn-empty .icon { font-size:2.6rem; margin-bottom:.4rem; }
.sn-empty b { display:block; font-size:1.05rem; margin-bottom:.25rem; }
.sn-empty span { opacity:.7; font-size:.88rem; }

/* ---------- buttons ---------- */
.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] button {
  border-radius: 10px; font-weight: 600; transition: transform .08s ease, box-shadow .15s ease, filter .15s ease; }
[data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primaryFormSubmit"] {
  background: linear-gradient(135deg,#6366f1,#4f46e5); border: none; color:#fff; }
[data-testid="stBaseButton-primary"]:hover, [data-testid="stBaseButton-primaryFormSubmit"]:hover {
  filter: brightness(1.1); box-shadow: 0 4px 14px rgba(99,102,241,.4); }
[data-testid="stBaseButton-secondary"]:hover { border-color: var(--sn-accent); color: var(--sn-accent); }
[class*="st-key-ask_rm_"] button { padding: 0.15rem 0.5rem; min-height: 2rem; min-width: 2rem; }
[class*="st-key-sugg_"] button { justify-content:flex-start; text-align:left; }
[class*="st-key-nb_btn_"] button { justify-content:flex-start; text-align:left; }

/* ---------- tabs ---------- */
[data-baseweb="tab-list"] { gap: .15rem; }
[data-baseweb="tab"] { padding-left:.55rem; padding-right:.55rem; font-weight:600; }
[data-baseweb="tab-highlight"] { background-color: var(--sn-accent) !important; }
[data-baseweb="tab"][aria-selected="true"] { color: var(--sn-accent) !important; }

/* ---------- chat ---------- */
[data-testid="stChatMessage"] { border-radius:14px; padding:.75rem 1rem; margin-bottom:.55rem;
                                border:1px solid var(--sn-border); }
[data-testid="stChatMessage"]:has(.sn-usr) { background: rgba(99,102,241,.10); border-color: rgba(99,102,241,.25); }
[data-testid="stChatMessage"]:has(.sn-ans) { background: var(--sn-surface); }
.sn-chip { display:inline-block; padding:3px 11px; margin:3px 6px 3px 0; border-radius:999px; font-size:.76rem;
           font-weight:600; background: rgba(99,102,241,.12); border:1px solid rgba(99,102,241,.35); }

/* ---------- source rows ---------- */
.sn-src-meta { opacity:.6; font-size:.74rem; margin:-.55rem 0 .35rem 1.9rem; }

/* ---------- flashcards ---------- */
.sn-card { min-height:230px; border-radius:20px; padding:28px 24px; display:flex; flex-direction:column;
           justify-content:center; align-items:center; text-align:center; color:#fff;
           background: linear-gradient(135deg,#4f46e5,#0891b2); box-shadow: 0 10px 28px rgba(15,23,42,.22);
           margin-bottom:.7rem; }
.sn-card.answer { background: linear-gradient(135deg,#047857,#0d9488); }
.sn-card-side { text-transform:uppercase; letter-spacing:.14em; font-size:.7rem; opacity:.85; margin-bottom:.8rem; }
.sn-card-text { font-size:1.12rem; line-height:1.55; font-weight:600; }

/* ---------- quiz ---------- */
.sn-score { font-size:1.5rem; font-weight:780; }
.sn-qnum { font-size:.72rem; font-weight:700; letter-spacing:.08em; text-transform:uppercase; color:var(--sn-accent); }

/* ---------- welcome ---------- */
.sn-hero { text-align:center; padding:2.6rem 1rem 1.4rem; }
.sn-hero h1 { font-size:2.6rem; font-weight:800; letter-spacing:-.02em; margin-bottom:.5rem; }
.sn-hero h1 span { background: linear-gradient(90deg,var(--sn-accent),var(--sn-accent-2));
                   -webkit-background-clip:text; background-clip:text; color:transparent; }
.sn-hero p { opacity:.72; font-size:1.08rem; max-width:660px; margin:0 auto; line-height:1.55; }
.sn-feature { border-radius:16px; padding:1.1rem 1.2rem; border:1px solid var(--sn-border);
              background: var(--sn-surface); height:100%; }
.sn-feature .ic { font-size:1.6rem; margin-bottom:.35rem; }
.sn-feature b { display:block; margin-bottom:.25rem; }
.sn-feature span { opacity:.72; font-size:.88rem; line-height:1.45; }
.sn-step { display:flex; gap:.8rem; align-items:flex-start; padding:.35rem 0; }
.sn-step .n { flex:0 0 28px; height:28px; border-radius:50%; background:linear-gradient(135deg,#6366f1,#06b6d4);
              color:#fff; font-weight:700; display:flex; align-items:center; justify-content:center; font-size:.85rem; }
</style>
"""


def inject() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def brand_html() -> str:
    return (
        '<div class="sn-brand"><div class="sn-logo">S</div>'
        '<div class="sn-brand-name">SmartNotebook <span>AI</span></div></div>'
    )
