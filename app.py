import streamlit as st
import pandas as pd
from src.agents import analyze_system
from src.graph import build_graph
from src.rag import load_knowledge, build_index, retrieve
import matplotlib.pyplot as plt
import networkx as nx

st.title("🔐 AI Cyber Threat Intelligence System")

query = st.text_input("Ask Security Question")

if st.button("Analyze Logs"):
    
    df, results = analyze_system()

    st.subheader("📊 Logs Data")
    st.dataframe(df)

    st.subheader("🚨 Threat Alerts")
    for ip, threat, action in results:
        st.write(f"{ip} → {threat} → {action}")

    # Graph visualization
    st.subheader("🧠 Attack Graph")
    G = build_graph(df)
    fig, ax = plt.subplots()
    nx.draw(G, with_labels=True, ax=ax)
    st.pyplot(fig)

    # RAG Insights
    docs = load_knowledge()
    index = build_index(docs)

    if query:
        insights = retrieve(query, docs, index)
        st.subheader("🔎 Security Insights")
        for i in insights:
            st.write(i)