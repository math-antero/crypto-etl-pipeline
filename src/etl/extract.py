import time

import requests


def should_retry(status_code: int) -> bool:
    """Diz se vale a pena repetir a requisição."""
    return status_code == 429 or 500 <= status_code <= 599


def backoff_delay(attempt: int) -> int:
    """Segundos de espera depois da tentativa de número `attempt`."""

    return 2 ** (attempt - 1) # Exponencial: 1, 2, 4, 8, ...
 

def get_with_retry(url: str, params: dict, headers: dict, max_attempts: int = 4): #Função que faz uma requisição GET para a URL especificada com os parâmetros e cabeçalhos fornecidos, e repete a requisição em caso de erro passageiro, até um máximo de tentativas definido por max_attempts
    """Faz um GET e repete quando o erro é passageiro."""
    for attempt in range(1, max_attempts + 1): #Laço que itera de 1 até max_attempts, representando o número da tentativa atual
        response = requests.get(url, params=params, headers=headers, timeout=10) #Faz uma requisição GET para a URL especificada com os parâmetros e cabeçalhos fornecidos, e define um tempo limite de 10 segundos para a resposta
        
        if not should_retry(response.status_code) or attempt == max_attempts: #Verifica se o código de status da resposta indica um erro passageiro ou se o número máximo de tentativas foi atingido
            response.raise_for_status()
            return response #Se não for um erro passageiro, retorna a resposta da requisição 

        delay = backoff_delay(attempt)
        print(f"Erro {response.status_code}. Tentando novamente em {delay} segundos...")
        time.sleep(delay)