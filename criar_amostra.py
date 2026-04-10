# Arquivo: criar_amostra.py
# Cria uma amostra aleatoria de 20 jogos do arquivo original


import csv
import random


def criar_amostra(arquivo_origem, arquivo_destino, qtd=20):
    """
    Cria um arquivo CSV com uma amostra aleatoria de jogos.
    
    Params:
        arquivo_origem: arquivo CSV original
        arquivo_destino: arquivo CSV de saida (a amostra)
        qtd: quantos jogos quer na amostra (padrao 20)
    """
    # Le o arquivo original
    with open(arquivo_origem, encoding="utf-8") as f:
        leitor = list(csv.reader(f))
    
    # Separa cabecalho e os dados
    cabecalho = leitor[0]
    dados = leitor[1:]
    
    # Escolhe jogos aleatorios
    amostra = random.sample(dados, qtd)
    
    # Salva a amostra
    with open(arquivo_destino, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(cabecalho)
        escritor.writerows(amostra)
    
    print(f"Pronto! Amostra de {qtd} jogos criada em: {arquivo_destino}")


# Se executar diretamente, cria a amostra
if __name__ == "__main__":
    criar_amostra("steam_games.csv", "steam_games_sample.csv", 20)