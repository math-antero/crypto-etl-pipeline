import os
from pprint import pprint  #importa a função pprint para imprimir objetos de forma legível

import requests  #módulo Requests para fazer requisições HTTP
from dotenv import load_dotenv

load_dotenv() #Carrega as variáveis de ambiente do arquivo .env

api_key = os.environ["API_KEY"] #Obtém a variável de ambiente API_KEY do arquivo .env
asset_ids = os.environ["ASSET_IDS"] #Obtém a variável de ambiente ASSET_IDS do arquivo .env

print(len(api_key)) #Imprime o tamanho da chave da API
print(asset_ids) #Imprime os IDs dos ativos


url = "https://api.coingecko.com/api/v3/coins/markets" #URL da API do CoinGecko para obter informações sobre os ativos

params = {
    "vs_currency": "usd", #Moeda de referência para os preços
    "ids": asset_ids, #IDs dos ativos a serem consultados
}

headers = {
    "x-cg-demo-api-key": api_key #Cabeçalho da requisição com a chave da API para autenticação
}

response = requests.get(url, params=params, headers=headers, timeout=10) #Faz uma requisição GET para a API do CoinGecko com os parâmetros e cabeçalhos especificados, e define um tempo limite de 10 segundos para a resposta

print(response.status_code) #Imprime o código de status da resposta da API
print(response.text) #Imprime o conteúdo da resposta da API em formato de texto

response.raise_for_status()
data = response.json() #Converte a resposta da API em formato JSON para um objeto Python
print(len(data)) #Imprime o tamanho da lista de dados retornada pela API
pprint(data[0]) #Imprime o primeiro item da lista de dados retornada pela API

