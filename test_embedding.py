from embeddings import create_embedding

text = "My name is Yukti"

embedding = create_embedding(text)

print("Length of embedding:", len(embedding))
print("First 10 values:")
print(embedding[:10])