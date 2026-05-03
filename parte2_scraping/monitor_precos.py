import requests
from bs4 import BeautifulSoup
import csv

# ==========================================
# Script de Web Scraping Logístico
# Objetivo: Extrair preços REAIS de combustíveis
# ==========================================

print("Logística Porto-Global: A tentar extrair preços reais do portal MaisGasolina...")

url = "https://www.maisgasolina.com/"
# O nosso disfarce agora é um Google Chrome novinho em folha
headers_disfarce = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

resposta = requests.get(url, headers=headers_disfarce)

if resposta.status_code == 200:
    soup = BeautifulSoup(resposta.text, 'html.parser')
    
    nome_planilha = "precos_reais_combustiveis.csv"
    
    with open(nome_planilha, 'w', newline='', encoding='utf-8-sig') as ficheiro_csv:
        escritor = csv.writer(ficheiro_csv, delimiter=';')
        escritor.writerow(["TIPO DE COMBUSTÍVEL / INFORMAÇÃO", "PREÇO"])
        
        dados_encontrados = 0
        
        # ESTRATÉGIA 1: Procurar Tabelas (a maioria dos preços está em tabelas)
        linhas_tabela = soup.find_all('tr')
        for linha in linhas_tabela:
            colunas = linha.find_all(['td', 'th'])
            # Limpar o texto e remover as quebras de linha
            textos = [col.text.strip().replace('\n', ' ') for col in colunas]
            
            # Se a linha tiver dados e pelo menos um símbolo de Euro, guardamos!
            if len(textos) >= 2 and any('€' in t for t in textos):
                escritor.writerow(textos)
                dados_encontrados += 1
                
        # ESTRATÉGIA 2: Fallback (Se o site não usar tabelas, procura pelo símbolo €)
        if dados_encontrados == 0:
            elementos_com_euro = soup.find_all(string=lambda t: t and '€' in t)
            for el in elementos_com_euro:
                # Pegar o texto "pai" para apanhar o nome do combustível junto com o valor
                texto_completo = el.parent.text.strip().replace('\n', ' ')
                
                # Filtramos para não apanhar blocos gigantes de texto inútil
                if 2 < len(texto_completo) < 100: 
                    escritor.writerow(["Preço Encontrado", texto_completo])
                    dados_encontrados += 1

    if dados_encontrados > 0:
        print(f"VITÓRIA! Encontrámos {dados_encontrados} registos de preços reais!")
        print(f"Pode abrir o ficheiro '{nome_planilha}' no Excel.")
    else:
        print("Conseguimos entrar no site, mas não encontrámos os preços com o formato esperado.")

else:
    print(f"Erro ao aceder à página. O site bloqueou o nosso disfarce! Código: {resposta.status_code}")