import csv
import json

produtos = []

with open("automatizacao_books.csv", newline="", encoding="utf-8-sig") as arquivo:
    reader = csv.DictReader(arquivo)
    for linha in reader:
        produtos.append({
            "id": f"B{int(linha['id']):03d}",
            "title": linha["title"].strip(),
            "brand": linha["brand"].strip(),
            "production_volume": int(linha["production_volume"]),
            "available_printing_methods": [
                m.strip() for m in linha["available_printing_methods"].split(",")
            ],
            "kit_id": linha["kit_id"].strip()
        })

with open("example_books.json", "w", encoding="utf-8") as saida:
    json.dump(produtos, saida, ensure_ascii=False, indent=4)