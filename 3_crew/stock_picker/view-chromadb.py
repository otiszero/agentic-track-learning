import os
import chromadb

# Path tuyệt đối theo vị trí file này -> chạy từ đâu cũng đúng
memory_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "memory")
client = chromadb.PersistentClient(path=memory_path)

collections = client.list_collections()
print("Collections:", [c.name for c in collections])

# Duyệt qua tất cả collection, không hardcode tên
for col in collections:
    print(f"\n===== {col.name} ({col.count()} items) =====")
    data = col.get(include=["documents", "metadatas"])
    for doc, meta in zip(data["documents"], data["metadatas"]):
        print(meta, "->", doc)
