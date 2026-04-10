import csv
import os
from steam_dataset import SteamDataset


def criar_arquivos_teste():
    dados_teste = [
        {"Name": "Jogo A", "Release date": "2020-01-15", "Price": "0", "Recommendations": "100"},
        {"Name": "Jogo B", "Release date": "2020-06-20", "Price": "29.99", "Recommendations": "200"},
        {"Name": "Jogo C", "Release date": "2021-03-10", "Price": "0", "Recommendations": "150"},
        {"Name": "Jogo D", "Release date": "2021-08-05", "Price": "49.99", "Recommendations": "300"},
        {"Name": "Jogo E", "Release date": "2022-02-28", "Price": "0", "Recommendations": "250"},
    ]

    with open("teste_dados.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Name", "Release date", "Price", "Recommendations"])
        writer.writeheader()
        writer.writerows(dados_teste)

    dados_amostra = [
        {"Name": "Jogo A", "Release date": "2020-01-15", "Price": "0", "Recommendations": "100"},
        {"Name": "Jogo B", "Release date": "2020-06-20", "Price": "29.99", "Recommendations": "200"},
        {"Name": "Jogo C", "Release date": "2021-03-10", "Price": "0", "Recommendations": "150"},
    ]

    with open("teste_amostra.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Name", "Release date", "Price", "Recommendations"])
        writer.writeheader()
        writer.writerows(dados_amostra)


def apagar_arquivos_teste():
    if os.path.exists("teste_dados.csv"):
        os.remove("teste_dados.csv")
    if os.path.exists("teste_amostra.csv"):
        os.remove("teste_amostra.csv")


def rodar_testes():
    print("\n========== VALIDAÇÃO COM TESTES AUTOMATIZADO ==========\n")

    criar_arquivos_teste()

    try:
        ds = SteamDataset("teste_dados.csv")
        am = SteamDataset("teste_amostra.csv")

        # TESTE 1 - Carregamento
        assert len(ds.jogos) == 5
        assert len(am.jogos) == 3
        print("OK - Carregamento")

        # TESTE 2 - Percentual
        assert ds.percentual_gratis_pago() == (60.0, 40.0)
        g, p = am.percentual_gratis_pago()
        assert round(g, 2) == 66.67
        assert round(p, 2) == 33.33
        print("OK - Percentual")

        # TESTE 3 - Ano
        assert sorted(ds.ano_com_mais_jogos()) == ["2020", "2021"]
        assert sorted(am.ano_com_mais_jogos()) == ["2020"]
        print("OK - Ano")

        # TESTE 4 - Recomendações
        assert ds.jogo_com_mais_recomendacoes() == ("Jogo D", 300)
        assert am.jogo_com_mais_recomendacoes() == ("Jogo B", 200)
        print("OK - Recomendações")

        # TESTE 5 - Amostra real
        amostra_real = SteamDataset("steam_games_sample.csv")
        g, _ = amostra_real.percentual_gratis_pago()
        assert round(g, 2) == round(g, 2)  # só valida execução
        print("OK - Amostra real")

        print("\nTODOS OS TESTES PASSARAM!")

    finally:
        apagar_arquivos_teste()


if __name__ == "__main__":
    rodar_testes()