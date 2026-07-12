from langchain_community.retrievers import WikipediaRetriever

retriever=WikipediaRetriever(top_k_results=2,lang='en')

docs=retriever.invoke("How banks make money")

for i,text in enumerate(docs):
    print(f"Documnet: {i+1}\n")
    print(text.page_content)

