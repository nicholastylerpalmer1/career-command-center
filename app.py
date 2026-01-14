import streamlit as st

st.set_page_config(page_title="Career Command Center", layout="centered")

st.title("🚀 Career Command Center")
st.write("Quick access to my professional tools.")

st.subheader("Links")

col1, col2 = st.columns(2)

with col1:
    st.link_button("💻 GitHub", "https://github.com/nicholastylerpalmer1")
    st.link_button("🧠 NeetCode", "https://neetcode.io")

with col2:
    st.link_button("🔗 LinkedIn", "www.linkedin.com/in/nicholas-palmer-0a8671329")
    st.link_button("📓 Notion", "https://notion.so")
