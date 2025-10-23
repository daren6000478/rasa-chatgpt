# check_txt_encoding.py
import os

DOCS_PATH = "./docs"

for fname in os.listdir(DOCS_PATH):
    if not fname.lower().endswith(".txt"):
        continue
    path = os.path.join(DOCS_PATH, fname)
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    print(f"\n--- {fname} ---")
    # mostrar los primeros 500 caracteres
    print(text[:500])
    # buscar caracteres extraños
    weird_chars = [c for c in text if not (32 <= ord(c) <= 126 or c in "áéíóúñÁÉÍÓÚÑ¿¡\n.,;:()\"'-")]
    if weird_chars:
        print(f"Caracteres raros encontrados: {set(weird_chars)}")
    else:
        print("No se encontraron caracteres raros.")