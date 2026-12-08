import time
import os
from openai import OpenAI
from sites.site_config import RESTRICTED_SITES
from sites.scraping import scrape_fextralife

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")

VECTOR_DB = []

oai = OpenAI(
    api_key=os.getenv("EMBEDDING_API_KEY") or "lm-studio",
    base_url=os.getenv("EMBEDDING_BASE_URL") or None,  # e.g. http://localhost:1234/v1 for LM Studio
)

def add_chunk_to_vector_db(chunk):
    embedding = oai.embeddings.create(
        input=chunk,
        model=EMBEDDING_MODEL,
    ).data[0].embedding

    VECTOR_DB.append((chunk, embedding))

# scraping
start = time.perf_counter()
for i, chunk in enumerate(RESTRICTED_SITES):
    chunk_text = scrape_fextralife(chunk["url"])
    add_chunk_to_vector_db(chunk_text)
end = time.perf_counter()
print(f"added all chunks to vector db in {end - start:.2f} seconds")

# similarity function
def cosine_similarity(a, b):
    dot_product = sum([x * y for x, y in zip(a, b)])
    norm_a = sum([x ** 2 for x in a]) ** 0.5
    norm_b = sum([x ** 2 for x in b]) ** 0.5
    return dot_product / (norm_a * norm_b)

# retrieval function to get the most relevant chunks based on the query
def retrieve(query, top_n=3):
    query_embedding = oai.embeddings.create(
        input=query,
        model=EMBEDDING_MODEL,
    ).data[0].embedding
    # temporary list to hold (chunk, similarity) tuples
    similarities = []
    for chunk, embedding in VECTOR_DB:
        #print(embedding, query_embedding)
        similarity = cosine_similarity(query_embedding, embedding)
        similarities.append((chunk, similarity))
    # sort by similarity in descending order, higher similarity = more relevant
    similarities.sort(key=lambda x: x[1], reverse=True)
    return similarities[:top_n]
