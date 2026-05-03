#!/bin/bash

# ==========================================
# Script de Automatização Logística
# Objetivo: Organizar logs diários da frota
# ==========================================

echo "Logística Porto-Global: Iniciando organização de ficheiros..."

# 1. Capturar a data atual para criar uma pasta organizada
DATA_HOJE=$(date +%Y-%m-%d)
PASTA_DESTINO="logs_$DATA_HOJE"

echo "A criar diretório para os logs de hoje: $PASTA_DESTINO"
mkdir -p "$PASTA_DESTINO"

# 2. Simular a criação de ficheiros de log de 5 camiões usando um Ciclo (For)
echo "A simular a receção de dados dos camiões..."

for i in {1..5}
do
    NOME_FICHEIRO="camiao_00$i.log"
    # Criar um ficheiro de texto com dados fictícios
    echo "Rota concluída. Combustível: OK. GPS: Ativo." > "$NOME_FICHEIRO"
    
    # Mover o ficheiro para a pasta do dia
    mv "$NOME_FICHEIRO" "$PASTA_DESTINO/"
    echo " -> Ficheiro $NOME_FICHEIRO guardado em $PASTA_DESTINO/"
done

# 3. Confirmar o sucesso usando uma Condição (If)
if [ -d "$PASTA_DESTINO" ]; then
    echo "Sucesso! Todos os ficheiros foram processados e guardados na pasta $PASTA_DESTINO."
else
    echo "Erro: A pasta $PASTA_DESTINO não foi encontrada."
fi
