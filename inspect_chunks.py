import faiss
import json
import numpy as np
from sentence_transformers import SentenceTransformer

# =====================================================
# CONFIGURACIÓN
# =====================================================
INDEX_PATH = "./faiss_index.index"
METADATA_PATH = "./faiss_metadata.json"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# =====================================================
# CARGA DE DATOS
# =====================================================
print("🔍 Cargando modelo de embeddings...")
embedder = SentenceTransformer(EMBEDDING_MODEL)

print("📦 Cargando índice FAISS y metadata...")
index = faiss.read_index(INDEX_PATH)

with open(METADATA_PATH, "r", encoding="utf-8") as f:
    metadata = json.load(f)

texts = [m["text"] for m in metadata if "text" in m]
print(f"✅ Se cargaron {len(texts)} fragmentos (chunks)\n")

# =====================================================
# FUNCIÓN DE INSPECCIÓN
# =====================================================
def inspect_query(query: str, top_k: int = 5):
    print(f"🧠 Consulta del usuario: {query}\n")

    query_emb = embedder.encode([query])
    distances, indices = index.search(query_emb, top_k)

    print(f"📚 Se recuperaron los {top_k} chunks más relevantes:\n")

    for rank, (idx, dist) in enumerate(zip(indices[0], distances[0]), start=1):
        print(f"--- CHUNK #{rank} --- (distancia: {dist:.4f})")
        print(texts[idx][:800].strip())  # muestra hasta 800 caracteres
        print("-" * 80)

    # Combinar los chunks para ver el contexto completo
    combined_context = "\n".join([texts[i] for i in indices[0]])
    print("\n🧩 CONTEXTO COMPLETO USADO POR EL MODELO:\n")
    print(combined_context)
    print("\n" + "=" * 100)

# =====================================================
# TEST INTERACTIVO
# =====================================================
if __name__ == "__main__":
    while True:
        query = input("\n❓ Ingresa una consulta (o 'salir' para terminar): ").strip()
        if query.lower() in ["salir", "exit", "quit"]:
            break
        inspect_query(query)
