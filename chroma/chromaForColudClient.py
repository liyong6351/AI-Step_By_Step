import chromadb

chroma_client = chromadb.CloudClient(
    tenant="1f8b50ec-6109-442d-b334-34b191ce1d75",
    database="Learn4AI",
    api_key="ck-ApVSC9VpwM2AbJSYk7mjS1frzT4aveRjg4uwYc4YGPd5",
)
collection = chroma_client.create_collection(name="my_collection")

collection.add(
    ids=["id1", "id2"],
    documents=[
        "This is a document about pineapple",
        "This is a document about oranges"
    ]
)
print("done")