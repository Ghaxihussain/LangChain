from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
load_dotenv()

emb = OpenAIEmbeddings(model = "text-embedding-3-large")


msg = "Who is virat Kholi?"

db = ["Virat Kholi is indian", "This is a ball", "This is a cake"]

msg_q = emb.embed_query(msg)


db_q = emb.embed_documents(db)


print(cosine_similarity([msg_q], db_q))



# with indexes u can find the similarity between the texts