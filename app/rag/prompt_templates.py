def build_prompt(question, docs):
    joined = "\n\n".join([f"{i+1}. {doc}" for i, doc in enumerate(docs)])
    return f"""Use the following context to answer the question:

{joined}

Question: {question}
Answer with citations to the documents used."""
