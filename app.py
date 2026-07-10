# import os
# from dotenv import load_dotenv

# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_community.vectorstores import FAISS
# from langchain_huggingface import HuggingFaceEmbeddings

# load_dotenv()

# # Load embeddings
# embeddings = HuggingFaceEmbeddings(
#     model_name="BAAI/bge-small-en-v1.5"
# )

# # Load FAISS index
# vectorstore = FAISS.load_local(
#     "vectorstore",
#     embeddings,
#     allow_dangerous_deserialization=True
# )

# # Gemini LLM
# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash"
# )

# print("RAG Chat Ready! Type your question...\n")

# while True:
#     query = input("You: ")

#     if query.lower() == "exit":
#         break

#     # Retrieve relevant docs
#     docs = vectorstore.similarity_search(query, k=3)

#     context = "\n\n".join([d.page_content for d in docs])

#     prompt = f"""
#     You are a helpful university assistant.

#     Context:
#     {context}

#     Question:
#     {query}

#     Answer clearly and simply.
#     """

#     response = llm.invoke(prompt)

#     print("\nBot:", response.content)
#     print("-" * 50)

# streamlit app
import os
import time
import streamlit as st
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# ── Load env ──────────────────────────────────────────────────────────────────
load_dotenv()

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="University RAG Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  /* ── Global ── */
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

  html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
  }

  /* ── Background ── */
  .stApp {
    background: #0f1117;
    color: #e2e8f0;
  }

  /* ── Sidebar ── */
  [data-testid="stSidebar"] {
    background: #161b27 !important;
    border-right: 1px solid #1e2a3a;
  }
  [data-testid="stSidebar"] * {
    color: #94a3b8 !important;
  }

  /* ── Metric cards ── */
  .metric-card {
    background: #161b27;
    border: 1px solid #1e2a3a;
    border-radius: 12px;
    padding: 18px 22px;
    text-align: center;
  }
  .metric-card .metric-value {
    font-size: 2rem;
    font-weight: 700;
    color: #60a5fa;
    line-height: 1;
  }
  .metric-card .metric-label {
    font-size: 0.75rem;
    color: #64748b;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 6px;
  }

  /* ── Chat bubbles ── */
  .chat-wrap {
    max-height: 480px;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 12px;
    padding: 4px 2px 16px;
    scrollbar-width: thin;
    scrollbar-color: #1e2a3a transparent;
  }

  .bubble-user {
    align-self: flex-end;
    background: #1d4ed8;
    color: #eff6ff;
    padding: 12px 18px;
    border-radius: 18px 18px 4px 18px;
    max-width: 75%;
    font-size: 0.9rem;
    line-height: 1.5;
  }

  .bubble-bot {
    align-self: flex-start;
    background: #161b27;
    border: 1px solid #1e2a3a;
    color: #cbd5e1;
    padding: 12px 18px;
    border-radius: 18px 18px 18px 4px;
    max-width: 80%;
    font-size: 0.9rem;
    line-height: 1.6;
  }

  .bubble-meta {
    font-size: 0.7rem;
    color: #475569;
    margin-top: 4px;
    padding: 0 4px;
  }

  /* ── Source cards ── */
  .source-card {
    background: #161b27;
    border: 1px solid #1e2a3a;
    border-left: 3px solid #3b82f6;
    border-radius: 8px;
    padding: 12px 16px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    color: #94a3b8;
    line-height: 1.6;
    margin-bottom: 8px;
  }
  .source-label {
    font-size: 0.68rem;
    font-weight: 600;
    color: #3b82f6;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 6px;
  }

  /* ── Input area ── */
  .stTextInput > div > div > input {
    background: #161b27 !important;
    border: 1px solid #1e2a3a !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
    font-family: 'Inter', sans-serif !important;
    padding: 12px 16px !important;
    font-size: 0.9rem !important;
  }
  .stTextInput > div > div > input:focus {
    border-color: #3b82f6 !important;
    box-shadow: 0 0 0 3px rgba(59,130,246,0.15) !important;
  }

  /* ── Buttons ── */
  .stButton > button {
    background: #1d4ed8 !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 10px 20px !important;
    font-family: 'Inter', sans-serif !important;
    transition: background 0.2s !important;
  }
  .stButton > button:hover {
    background: #2563eb !important;
  }

  /* ── Section headers ── */
  .section-header {
    font-size: 0.7rem;
    font-weight: 700;
    color: #475569;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin: 20px 0 10px;
    border-bottom: 1px solid #1e2a3a;
    padding-bottom: 6px;
  }

  /* ── Divider ── */
  hr { border-color: #1e2a3a !important; }

  /* ── Spinner ── */
  .stSpinner { color: #3b82f6 !important; }

  /* ── Expander ── */
  .streamlit-expanderHeader {
    background: #161b27 !important;
    border-radius: 8px !important;
    color: #94a3b8 !important;
    font-size: 0.85rem !important;
  }
</style>
""", unsafe_allow_html=True)

# ── Session state init ─────────────────────────────────────────────────────────
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []          # list of (role, text, sources, latency)
if "total_queries" not in st.session_state:
    st.session_state.total_queries = 0
if "total_tokens_est" not in st.session_state:
    st.session_state.total_tokens_est = 0
if "avg_latency" not in st.session_state:
    st.session_state.avg_latency = []
if "last_sources" not in st.session_state:
    st.session_state.last_sources = []
if "pending_query" not in st.session_state:
    st.session_state.pending_query = ""        # holds query between reruns
if "input_key" not in st.session_state:
    st.session_state.input_key = 0             # bump to clear text input

# ── Load models (cached so no reload on every interaction) ────────────────────
@st.cache_resource(show_spinner="Loading embeddings & vector store…")
def load_resources():
    embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
    vectorstore = FAISS.load_local(
        "vectorstore",
        embeddings,
        allow_dangerous_deserialization=True,
    )
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    return embeddings, vectorstore, llm

embeddings, vectorstore, llm = load_resources()

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎓 RAG Assistant")
    st.markdown("---")

    # Stats
    n_q   = st.session_state.total_queries
    n_msg = len([h for h in st.session_state.chat_history if h[0] == "Bot"])
    avg_l = (
        round(sum(st.session_state.avg_latency) / len(st.session_state.avg_latency), 1)
        if st.session_state.avg_latency else 0
    )

    st.markdown('<p class="section-header">Session Stats</p>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f'<div class="metric-card"><div class="metric-value">{n_q}</div><div class="metric-label">Queries</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="metric-card"><div class="metric-value">{avg_l}s</div><div class="metric-label">Avg Speed</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Settings
    st.markdown('<p class="section-header">Retrieval Settings</p>', unsafe_allow_html=True)
    k_docs = st.slider("Docs to retrieve (k)", min_value=1, max_value=8, value=3)
    show_sources = st.toggle("Show source excerpts", value=True)
    stream_mode  = st.toggle("Streaming response", value=False)

    st.markdown("---")
    st.markdown('<p class="section-header">Stack</p>', unsafe_allow_html=True)
    st.markdown("""
    - 🔍 **FAISS** — vector search  
    - 🤗 **BGE-small** — embeddings  
    - ✨ **Gemini 2.5 Flash** — LLM  
    - 🦜 **LangChain** — orchestration
    """)

    st.markdown("---")
    if st.button("🗑️ Clear chat", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.total_queries = 0
        st.session_state.avg_latency = []
        st.session_state.last_sources = []
        st.rerun()

# ── Main layout ───────────────────────────────────────────────────────────────
st.markdown("## 🎓 University RAG Assistant")
st.markdown('<p style="color:#64748b;font-size:0.9rem;margin-top:-8px">Ask anything from your lecture PDFs — powered by FAISS + Gemini</p>', unsafe_allow_html=True)
st.markdown("---")

# Two-column layout: chat | sources
chat_col, src_col = st.columns([3, 2], gap="large")

# ── Chat column ───────────────────────────────────────────────────────────────
with chat_col:
    st.markdown('<p class="section-header">💬 Conversation</p>', unsafe_allow_html=True)

    # Render chat history
    if st.session_state.chat_history:
        chat_html = '<div class="chat-wrap">'
        for entry in st.session_state.chat_history:
            role, text = entry[0], entry[1]
            latency    = entry[3] if len(entry) > 3 else None
            if role == "You":
                chat_html += f'<div class="bubble-user">🧑 {text}</div>'
            else:
                lat_str = f" · {latency}s" if latency else ""
                chat_html += f'<div class="bubble-bot">🤖 {text}<div class="bubble-meta">Gemini 2.5 Flash{lat_str}</div></div>'
        chat_html += '</div>'
        st.markdown(chat_html, unsafe_allow_html=True)
    else:
        st.markdown(
            '<div style="color:#475569;font-size:0.88rem;padding:32px 0;text-align:center">No conversation yet — ask your first question below 👇</div>',
            unsafe_allow_html=True
        )

    # Input row
    st.markdown("<br>", unsafe_allow_html=True)
    input_col, btn_col = st.columns([5, 1])
    with input_col:
        query = st.text_input(
            "query_input",
            placeholder="e.g. What is supervised learning?",
            label_visibility="collapsed",
            key=f"query_input_{st.session_state.input_key}",   # key changes → clears box
        )
    with btn_col:
        send = st.button("Send", use_container_width=True)

    # Capture query on Send (avoid re-processing on every rerun)
    if send and query.strip():
        st.session_state.pending_query = query.strip()
        st.session_state.input_key += 1          # clear the text box on next render
        st.rerun()

# ── Sources column ────────────────────────────────────────────────────────────
with src_col:
    st.markdown('<p class="section-header">📄 Retrieved Sources</p>', unsafe_allow_html=True)

    if st.session_state.last_sources and show_sources:
        for i, doc in enumerate(st.session_state.last_sources, 1):
            snippet = doc.page_content[:280].replace("\n", " ").strip()
            if len(doc.page_content) > 280:
                snippet += "…"
            src_name = doc.metadata.get("source", f"Document {i}")
            page_num = doc.metadata.get("page", "—")
            st.markdown(f"""
            <div class="source-card">
              <div class="source-label">Source {i} · {os.path.basename(str(src_name))} · p.{page_num}</div>
              {snippet}
            </div>
            """, unsafe_allow_html=True)
    elif not show_sources:
        st.markdown('<div style="color:#475569;font-size:0.85rem">Source display is off — toggle it in the sidebar.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div style="color:#475569;font-size:0.85rem">Sources will appear here after your first query.</div>', unsafe_allow_html=True)

# ── Query handling (runs only when pending_query is set) ──────────────────────
def invoke_with_retry(llm, prompt, max_retries=4):
    """Call llm.invoke with exponential backoff on 429 rate-limit errors."""
    import re
    for attempt in range(max_retries):
        try:
            return llm.invoke(prompt)
        except Exception as e:
            err = str(e)
            if "429" in err or "RESOURCE_EXHAUSTED" in err:
                # Try to parse the suggested retry delay from the error message
                match = re.search(r"retry in (\d+)", err, re.IGNORECASE)
                wait  = int(match.group(1)) + 2 if match else (2 ** attempt) * 5
                if attempt < max_retries - 1:
                    placeholder = st.empty()
                    for remaining in range(wait, 0, -1):
                        placeholder.warning(
                            f"⏳ Gemini free-tier limit hit. Retrying in **{remaining}s** "
                            f"(attempt {attempt + 1}/{max_retries})…"
                        )
                        time.sleep(1)
                    placeholder.empty()
                else:
                    raise RuntimeError(
                        "Rate limit reached after all retries. "
                        "Wait a minute or upgrade to a paid Gemini API plan."
                    ) from e
            else:
                raise   # re-raise non-rate-limit errors immediately

if st.session_state.pending_query:
    active_query = st.session_state.pending_query
    st.session_state.pending_query = ""          # clear immediately — prevents re-run loop

    try:
        with st.spinner("Searching docs and generating answer…"):
            t0 = time.time()

            docs    = vectorstore.similarity_search(active_query, k=k_docs)
            context = "\n\n".join([d.page_content for d in docs])

            prompt = f"""You are a helpful university assistant.

Use the context below to answer the question.

Context:
{context}

Question:
{active_query}

Answer in simple and clear words."""

            response = invoke_with_retry(llm, prompt)
            answer   = response.content
            elapsed  = round(time.time() - t0, 1)

        est_tokens = len(prompt + answer) // 4
        st.session_state.total_tokens_est += est_tokens
        st.session_state.total_queries    += 1
        st.session_state.avg_latency.append(elapsed)
        st.session_state.last_sources = docs

        st.session_state.chat_history.append(("You", active_query, [],   None))
        st.session_state.chat_history.append(("Bot", answer,       docs, elapsed))

    except Exception as e:
        st.error(f"❌ {e}")

    st.rerun()