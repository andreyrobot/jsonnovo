import json
# 📘 Exercício 1 — Convertendo JSON para dicionário
dados_json = '{"produto":"Caderno", "preco": 12.5, "estoque": 30}'

dados_python = json.loads(dados_json)

print("Saída esperada")
print("Seu Produto é:")
print(dados_python["produto"])
print("Com o preco De:")
print(dados_python["preco"])