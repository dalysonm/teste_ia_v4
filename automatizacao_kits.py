import csv
import json

kits = {}

with open("automatizacao_kits.csv", newline="", encoding="utf-8-sig") as arquivo:
    reader = csv.DictReader(arquivo)

    for linha in reader:
        kit_id = f"K{int(linha['id']):03d}"
        name = linha["name"].strip()
        book_id = linha["book_ids"].strip()

        if kit_id not in kits:
            kits[kit_id] = {
                "id": kit_id,
                "name": name,
                "book_ids": []
            }

        if book_id:
            kits[kit_id]["book_ids"].append(book_id)

# converte dict → lista
produtos = list(kits.values())

with open("example_kits.json", "w", encoding="utf-8") as saida:
    json.dump(produtos, saida, ensure_ascii=False, indent=4)