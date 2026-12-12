"""SmartNotebook AI — chat with your documents and turn them into study materials.

Run locally with:  streamlit run app.py
"""

import html

import streamlit as st

st.set_page_config(
    page_title="SmartNotebook AI",
    page_icon="📓",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------------------------
# SINGLE-FILE BUNDLE: the project's core/ and ui/ modules are stored below
# (compressed). On start-up they are unpacked into a temp folder and imported
# normally, so this one app.py + requirements.txt is all you need to deploy.
# ---------------------------------------------------------------------------
import base64 as _b64
import json as _json
import sys as _sys
import tempfile as _tempfile
import zlib as _zlib
from pathlib import Path as _Path

_BUNDLE = (
    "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"
    "ki8OMPe5ricdSWWj7T2nTJHTI5kKb/8vG7Emng=="
)


def _unpack_bundle() -> None:
    pkg_dir = _Path(_tempfile.gettempdir()) / "smartnotebook_pkg"
    files = _json.loads(_zlib.decompress(_b64.b64decode("".join(_BUNDLE))).decode("utf-8"))
    for name, source in files.items():
        target = pkg_dir / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists() or target.read_text(encoding="utf-8") != source:
            target.write_text(source, encoding="utf-8")
    (pkg_dir / "data").mkdir(exist_ok=True)
    if str(pkg_dir) not in _sys.path:
        _sys.path.insert(0, str(pkg_dir))


_unpack_bundle()

from ui import chat, sidebar, sources, studio, styles  # noqa: E402
from ui.state import get_ai, get_db, get_model, show_flashes  # noqa: E402


def render_welcome(db) -> None:
    st.markdown(
        '<div class="sn-hero"><h1>Your documents, <span>made smart</span></h1>'
        "<p>Upload PDFs, Word documents and text files. Ask questions and get cited answers, "
        "then turn your sources into summaries, flashcards and quizzes.</p></div>",
        unsafe_allow_html=True,
    )
    _, centre, _ = st.columns([1, 1.6, 1])
    with centre:
        with st.container(border=True):
            st.markdown("**Create your first notebook**")
            with st.form("welcome_create", clear_on_submit=True, border=False):
                name = st.text_input("Notebook name", placeholder="e.g. Biology 101", max_chars=80,
                                     key="welcome_nb_name", label_visibility="collapsed")
                if st.form_submit_button("🚀 Create my first notebook", type="primary", width="stretch"):
                    name = (name or "").strip()
                    if not name:
                        st.error("Please enter a notebook name.")
                    else:
                        st.session_state.notebook_id = db.create_notebook(name)
                        st.rerun()

    st.write("")
    features = [
        ("📚", "Sources", "Upload PDF, DOCX and TXT files into separate notebooks."),
        ("💬", "Grounded chat", "Answers come only from your documents, with page references."),
        ("🎓", "Studio", "Summaries, key points, simple explanations, flashcards and quizzes."),
        ("🗒️", "Notes", "Write your own notes and save AI answers for later."),
    ]
    cols = st.columns(len(features), gap="medium")
    for col, (icon, title, text) in zip(cols, features):
        col.markdown(
            f'<div class="sn-feature"><div class="ic">{icon}</div><b>{title}</b><span>{text}</span></div>',
            unsafe_allow_html=True,
        )

    st.write("")
    _, steps, _ = st.columns([1, 1.6, 1])
    with steps:
        st.markdown("**How it works**")
        for n, text in enumerate(
            ["Create a notebook", "Upload your documents", "Chat, or generate study material in the Studio"], 1
        ):
            st.markdown(f'<div class="sn-step"><div class="n">{n}</div><div>{text}</div></div>',
                        unsafe_allow_html=True)


def main() -> None:
    styles.inject()
    db = get_db()
    notebook_id = sidebar.render(db)
    if notebook_id is None:
        show_flashes()
        render_welcome(db)
        return

    notebook = db.get_notebook(notebook_id)
    ai = get_ai()

    docs_count = len(db.list_documents(notebook_id))
    notes_count = len(db.list_notes(notebook_id))
    chats_count = sum(1 for m in db.list_messages(notebook_id) if m["role"] == "user")
    ai_pill = f"✨ {html.escape(get_model())}" if ai is not None else "🔑 AI off"
    st.markdown(
        '<div class="sn-banner"><div>'
        f'<div class="sn-banner-title">📓 {html.escape(notebook["name"])}</div>'
        '<div class="sn-banner-sub">Chat with your sources and build study material</div></div>'
        '<div class="sn-pills">'
        f'<span class="sn-pill">📚 {docs_count} source{"s" if docs_count != 1 else ""}</span>'
        f'<span class="sn-pill">💬 {chats_count} question{"s" if chats_count != 1 else ""}</span>'
        f'<span class="sn-pill">🗒️ {notes_count} note{"s" if notes_count != 1 else ""}</span>'
        f'<span class="sn-pill">{ai_pill}</span></div></div>',
        unsafe_allow_html=True,
    )
    if ai is None:
        st.warning(
            "AI features are off until a Gemini API key is configured — see **AI settings** in the sidebar.",
            icon="🔑",
        )
    show_flashes()

    col_sources, col_chat, col_studio = st.columns([1.2, 1.85, 1.7], gap="medium")
    with col_sources:
        selected_ids, docs = sources.render(db, ai, notebook_id)
    with col_chat:
        chat.render(db, ai, notebook_id, selected_ids, docs)
    with col_studio:
        studio.render(db, ai, notebook_id, selected_ids)


main()
