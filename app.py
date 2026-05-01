
import streamlit as st
from src.agents.agents import grader, analyzer, tutor
from src.rag.vector_store import search

st.title("🤖 Multi-Agent AI Tutor")

q = st.text_input("Question")
a = st.text_input("Your Answer")

if st.button("Run"):
    st.write("### Grader")
    st.write(grader(q,a))
    st.write("### Analyzer")
    st.write(analyzer(a))
    ctx = search(q)
    st.write("### Knowledge")
    st.write(ctx)
    st.write("### Tutor")
    st.write(tutor(q, ctx))
