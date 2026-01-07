import csv
import json

produtos = []

# Lendo o arquivo CSV
with open("automatizacao_suppliers.csv", newline="", encoding="utf-8") as arquivo:
    reader = csv.DictReader(arquivo)
    for i, linha in enumerate(reader, start=1):
        # Usamos o .strip() para limpar espaços e 'or 0' para evitar erro com campos vazios
        item = {
            "id": f"S{i:03d}",  # Adicionado o prefixo 'S' para ficar S001, S002...
            "name": linha["name"],
            "capacities": {
                "digital": int(linha["digital"].strip() or 0),
                "plana": int(linha["plana"].strip() or 0)
            }
        }
        produtos.append(item)

# Exportar para JSON
with open("example_suppliers.json", "w", encoding="utf-8") as saida:
    json.dump(produtos, saida, ensure_ascii=False, indent=4)