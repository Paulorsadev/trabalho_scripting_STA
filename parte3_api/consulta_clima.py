import requests
import json

# ==========================================
# Script de API Logística
# Objetivo: Consultar meteorologia do IPMA e guardar histórico
# ==========================================

print("Logística Porto-Global: A consultar o radar meteorológico (IPMA)...")

# 1. Definir a API pública do IPMA para o Porto
url_api = "https://api.ipma.pt/open-data/forecast/meteorology/cities/daily/1131200.json"

# 2. Realizar o pedido à API
resposta = requests.get(url_api)

if resposta.status_code == 200:
    # 3. Processar a resposta JSON
    dados_json = resposta.json()
    
    # ---------------------------------------------------------
    # NOVO: Guardar os dados brutos da API num ficheiro JSON
    nome_ficheiro = "historico_clima_porto.json"
    with open(nome_ficheiro, 'w', encoding='utf-8') as ficheiro:
        # O indent=4 deixa o ficheiro JSON bonito e fácil de ler
        json.dump(dados_json, ficheiro, ensure_ascii=False, indent=4)
    print(f"[OK] Dados guardados no ficheiro: {nome_ficheiro}")
    # ---------------------------------------------------------
    
    # 4. Extrair e apresentar a informação para os motoristas
    previsao_hoje = dados_json['data'][0]
    data_previsao = previsao_hoje['forecastDate']
    temp_max = previsao_hoje['tMax']
    temp_min = previsao_hoje['tMin']
    prob_chuva = previsao_hoje['precipitaProb']
    
    print("\n=== PREVISÃO METEOROLÓGICA: PORTO ===")
    print(f"Data: {data_previsao}")
    print(f"Temperatura Máxima: {temp_max}ºC")
    print(f"Temperatura Mínima: {temp_min}ºC")
    print(f"Probabilidade de Chuva: {prob_chuva}%")
    
    if float(prob_chuva) > 50:
        print("-> AVISO À FROTA: Cuidado na estrada, piso molhado previsto para o Porto!")
    else:
        print("-> CONDIÇÕES BOAS: Viagem segura para a frota no Porto.")
        
else:
    print(f"Erro ao contactar a API do IPMA. Código: {resposta.status_code}")