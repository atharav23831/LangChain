from langchain_huggingface import HuggingFaceEmbeddings
embedding=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
ex="my name is Atharav date"
res=embedding.embed_query(ex);
print(res)
