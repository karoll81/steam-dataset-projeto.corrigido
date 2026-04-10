# Arquivo: main.py
# Programa principal que responde as 3 perguntas


from steam_dataset import SteamDataset


def main():
    """Funcao principal que faz todas as analises."""
    
    print("="*50)
    print("ANALISE DE JOGOS DA STEAM")
    print("="*50)
    print()
    
    # === ANALISE DO ARQUIVO COMPLETO ===
    print("--- ARQUIVO COMPLETO ---")
    
    # Carrega os dados
    dataset = SteamDataset("steam_games.csv")
    print(f"Total de jogos: {dataset.total_jogos()}")
    print()
    
    # Pergunta 1: Gratis ou pago?
    gratis, pago = dataset.percentual_gratis_pago()
    print(f"Percentual de jogos gratuitos: {gratis:.2f}%")
    print(f"Percentual de jogos pagos: {pago:.2f}%")
    print()
    
    # Pergunta 2: Qual ano teve mais lancamentos?
    anos = dataset.ano_com_mais_jogos()
    print(f"Ano(s) com mais jogos lançados: {', '.join(anos)}")
    print()
    
    # === ANALISE DA AMOSTRA ===
    print("--- AMOSTRA DE 20 JOGOS ---")
    
    amostra = SteamDataset("steam_games_sample.csv")
    print(f"Total de jogos na amostra: {amostra.total_jogos()}")
    print()
    
    # Pergunta 1: Gratis ou pago?
    gratis, pago = amostra.percentual_gratis_pago()
    print(f"Percentual de jogos gratuitos: {gratis:.2f}%")
    print(f"Percentual de jogos pagos: {pago:.2f}%")
    print()
    
    # Pergunta 2: Qual ano teve mais lancamentos?
    anos = amostra.ano_com_mais_jogos()
    print(f"Ano(s) com mais jogos lançados: {', '.join(anos)}")
    print()
    
    print("="*50)
    print("FIM!")
    print("="*50)


if __name__ == "__main__":
    main()    