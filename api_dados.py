# Importar a biblioteca requests para fazer requisições HTTP
import requests

# Função para buscar o preço atual uma ação na API BRAPI
def buscar_preco_acao(ticker):

    """
    Busca o preço atual e a variação de uma ação na API BRAPI.
    
    Parâmetros:
    ticker (str): O ticker da ação a ser consultada.

    Retorna:
    dict: Um dicionário contendo o preço atual e a variação da ação.
    """

    # URL da API BRAPI para buscar dados da ação
    url = f"https://brapi.dev/api/quote/{ticker}"

    try:
        # Faz a requisição GET para a API
        response = requests.get(url)

        # Verifica se a requisição foi bem-sucedida
        if response.status_code == 200:
            # Converte a resposta JSON em um dicionário Python
            dados = response.json()

            # Verifica se há resultados na resposta
            if dados['results']:
               # Extrai os dados da ação
               acao = dados['results'][0]

               # Retorna um dicionário com as informações relevantes
               return {
                   "preco": acao['regularMarketPrice'],
                    "variacao": acao['regularMarketChangePercent']
                }
        else:
            print(f"Erro ao buscar dados para o ticker {ticker}. Status code: {response.status_code}")
            return None

    except KeyError as erro:
        # Trata erro de chave inexistente no dicionário
        print(f"Erro ao processar os dados da ação: {erro}")
        return None
    except Exception as erro:
        # Trata outros erros gerais
        print(f"Erro ao conectar com a API: {erro}")
        return None

    # Função para atualizar todos os preços do portfólio
def atualizar_precos(portfolio):
    """
    Docstring para atualizar_precos
    
    :param portfolio: Descrição
    """

    print("\nAtualizando Preços das Ações...\n")

    # Itera sobre cada ação no portfólio
    for ticker in portfolio:
        dados_acao = buscar_preco_acao(ticker)
        if dados_acao:
            # Atualiza o preço no portfólio
            portfolio[ticker]['preco_atualizado'] = dados_acao['preco']
            portfolio[ticker]['variacao'] = dados_acao['variacao']
            print(f"Preço de {ticker} atualizado para R$ {dados_acao['preco']:.2f} (com variação de {dados_acao['variacao']:+.2f}%)")
        else:
            print(f"Não foi possível atualizar.")

            print("Atualização de preços concluída.\n")
