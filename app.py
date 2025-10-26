import streamlit as st
from backend.rag_chain import query_product_knowledge

user_query = st.text_input("Ask about your product:")
if st.button("Get Answer"):
    with st.spinner("Generating answer..."):
        answer, results = query_product_knowledge(user_query, top_k=3)
        st.success("Answer:")
        st.write(answer)

        st.subheader("Sources Used:")
        for i, row in enumerate(results):
            st.write(f"{i+1}. {row['content'][:150]}...")


