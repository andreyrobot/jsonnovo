import json

# Uma string no formato de json
dados_json = '"{nome":"Ana","idade":25, "cidade":"São Paulo"}'

# Convertendo  string json em um Dicionario Pytho

dados_python = json.loads(dados_json)

print(dados_python["nome"])# Saida De string
print(dados_python["idade"])# Saida De inteiro
print(dados_python["cidade"])