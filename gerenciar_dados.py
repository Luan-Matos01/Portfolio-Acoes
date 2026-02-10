# Importar a biblioteca json para manipulação de dados JSON
import json
import os # Para manipulação de arquivos

# Nome do arquivo onde os dados do portfólio serão salvos
ARQUIVO_PORTFOLIO = "dados_acoes.json"

# Função para salvar o portfólio em um arquivo JSON
def salvar_portfolio(portfolio):
    """
    Salva o portfólio de ações em um arquivo JSON.

    Parâmetros:
    portfolio (dict): Dicionário contendo os dados do portfólio.
    """
    try:
        # Abre o arquivo em modo de escrita
        with open(ARQUIVO_PORTFOLIO, 'w') as arquivo:
            # Converte o dicionário em JSON e salva no arquivo
            json.dump(portfolio, arquivo, indent=4, ensure_ascii=False)
        print("Portfólio salvo com sucesso.")
    except Exception as erro:
        print(f"Erro ao salvar o portfólio: {erro}")

        # Função para carregar o portfólio de um arquivo JSON
def carregar_portfolio():
    """
    Carrega o portfólio de ações de um arquivo JSON.

    Retorna:
    dict: Dicionário contendo os dados do portfólio.
    """
    try:
        # Verifica se o arquivo existe
        if os.path.exists(ARQUIVO_PORTFOLIO):
            # Abre o arquivo em modo leitura (r)
            with open(ARQUIVO_PORTFOLIO, 'r', encoding='utf-8') as arquivo:
                # Converte o JSON em dicionário Python
                portfolio = json.load(arquivo)
            print("Portfólio carregado com sucesso!")
            return portfolio
        else:
            # Se o arquivo não existe, retorna um dicionário vazio
            print("Nenhum portfólio salvo encontrado. Iniciando com portfólio vazio.")
            return {}
    except Exception as erro:
        print(f"Erro ao carregar o portfólio: {erro}")