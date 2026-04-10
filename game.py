# Arquivo: game.py
# Esse arquivo tem a classe que representa cada jogo


class Game:
    """
    Representa um jogo do Steam.
    """
    
    def __init__(self, nome, data_lancamento, preco, recomendacoes):
        """
        Cria um novo jogo.
        
        Params:
            nome: nome do jogo
            data_lancamento: quando o jogo foi lancado
            preco: preco do jogo (vem como texto, convertemos para numero)
            recomendacoes: quantas recomendacoes tem (vem como texto)
        """
        self.nome = nome
        self.data_lancamento = data_lancamento
        
        # Transforma o preco em numero
        # Se nao tiver preco, significa que e gratuito
        if preco == "":
            self.preco = 0.0
        else:
            self.preco = float(preco)
        
        # Transforma recomendacoes em numero
        # Se nao tiver, fica 0
        if recomendacoes == "":
            self.recomendacoes = 0
        else:
            self.recomendacoes = int(recomendacoes)
    
    # Verifica se o jogo e gratis
    def e_gratis(self):
        """Retorna True se o preco for 0."""
        return self.preco == 0
    
    # Pega so o ano da data
    def get_ano(self):
        """Pega o ano de lancamento (os 4 ultimos digitos da data)."""
        if len(self.data_lancamento) >= 4:
            return self.data_lancamento[-4:]
        return "Desconhecido"