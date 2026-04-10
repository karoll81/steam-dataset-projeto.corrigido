# Arquivo: steam_dataset.py
import csv


class SteamDataset:
    def __init__(self, arquivo):
        self.jogos = []
        self.carregar_dados(arquivo)

    def carregar_dados(self, arquivo):
        with open(arquivo, encoding="utf-8") as f:
            leitor = csv.DictReader(f)
            for linha in leitor:
                self.jogos.append(linha)

    def percentual_gratis_pago(self):
        total = len(self.jogos)
        gratis = 0

        for jogo in self.jogos:
            preco = jogo["Price"]

            if preco == "0" or preco == "0.0":
                gratis += 1

        pago = total - gratis

        perc_gratis = (gratis / total) * 100
        perc_pago = (pago / total) * 100

        return round(perc_gratis, 2), round(perc_pago, 2)

    def ano_com_mais_jogos(self):
        contagem = {}

        for jogo in self.jogos:
            data = jogo["Release date"]

            if data:
                try:
                    if "-" in data:
                        # formato: 2020-01-15
                        ano = data.split("-")[0]
                    else:
                        # formato: Dec 1, 2022
                        ano = data.strip()[-4:]

                    if ano.isdigit():
                        contagem[ano] = contagem.get(ano, 0) + 1
                except:
                    continue

        if not contagem:
            return []

        max_valor = max(contagem.values())

        return sorted([ano for ano, qtd in contagem.items() if qtd == max_valor])

    def jogo_com_mais_recomendacoes(self):
        maior = 0
        nome_jogo = ""

        for jogo in self.jogos:
            try:
                rec = int(jogo["Recommendations"])
            except:
                rec = 0

            if rec > maior:
                maior = rec
                nome_jogo = jogo["Name"]

        return nome_jogo, maior

    def total_jogos(self):
        return len(self.jogos)