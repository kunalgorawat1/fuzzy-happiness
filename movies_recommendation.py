import os
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
# import requests
from dotenv import load_dotenv

load_dotenv()

uri = os.getenv("MONGODB_URI")

# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))

# Send a ping to confirm a successful connection

db = client.sample_mflix
collection = db.movies
items = collection.find().limit(6)

for item in items:
    print(item)

client.admin.command('ping')
print("Pinged your deployment. You successfully connected to MongoDB!")

# hf_token = os.getenv("HF_TOKEN")
# embedding_url = os.getenv("EMBEDDING_URL")

# def generate_embedding(text: str) -> list[float]:

#     response = requests.post(
#         embedding_url,
#         headers={"Authorization": f"Bearer {hf_token}"},
#         json={"inputs": [text]}
#     )

#     if response.status_code != 200:
#         raise ValueError(f"Request failed with status code {response.status_code}: {response.text}")
    
#     return response.json()

# res = generate_embedding("Fc barcelona is incredible!")

# print(res)

from sentence_transformers import SentenceTransformer
def generate_embedding(text):
    sentences = [text]
    model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
    embeddings = model.encode(sentences)
    return embeddings.tolist()[0]

# embeddings = generate_embedding()
# print(embeddings)

# get plot 
# for doc in collection.find({'plot': {"$exists": True}}).lim 

query = "A con artist patient."

results = collection.aggregate([
    {
        "$vectorSearch": {
            "queryVector": generate_embedding(query),
            "path": "plot_embedding_hf",
            "numCandidates": 100,
            "limit": 4,
            "index": "PlotSemanticSearch",
        }
    }
])

for item in results:
    print(f"Movie Name: {item["title"]}, \nMovie plot: {item["plot"]}\n")