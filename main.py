"""
Sistema de Gestão de Portfólio de Ações
Autor: Luan Lira de Matos
Data: 2026-01-26

Este sistema permite aos usuários gerenciar seu portfólio de ações,
incluindo funcionalidades para adicionar, remover e visualizar ações,
bem como calcular o valor total do portfólio.

"""
# Importação de bibloteca para manipulação de datas
from datetime import datetime

# Importação das funções do módulo api_dados
from api_dados import buscar_preco_acao

# Importação das funções do módulo gerenciar_dados
from gerenciar_dados import salvar_portfolio, carregar_portfolio

# Função para adicionar uma ação ao portfólio
def adicionar_acao(portfolio):
    ticker = input("Digite o ticker da ação: ").upper()
    quantidade = int(input("Digite a quantidade de ações: "))
    preco = float(input("Digite o preço da ação: "))
    portfolio[ticker] = {"quantidade": quantidade, "preco": preco}
    print(f"Ação {ticker} adicionada ao portfólio!")

# Função para remover uma ação do portfólio
def remover_acao(portfolio):
    ticker = input("Digite o ticker da ação a remover: ").upper()
    if ticker in portfolio:
        del portfolio[ticker]
        print(f"Ação {ticker} removida do portfólio!")
    else:
        print("Ação não encontrada no portfólio.")

# Função para visualizar o portfólio
def visualizar_portfolio(portfolio):
    if not portfolio:
        print("Portfólio vazio.")
    else:
        print("\n" + "=" * 90)
        print(f"{'TICKER':<8} {'QTD':<8} {'PREÇO COMPRA':<15} {'PREÇO ATUAL':<15} {'VARIAÇÃO':<12} {'DATA':<15}")
        print("=" * 90)
        for ticker, dados in portfolio.items():
            variacao = dados.get('variacao', 0)  # Se não tiver variação, mostra 0
            print(f"{ticker:<8} {dados['quantidade']:<8} R$ {dados['preco']:<13.2f} R$ {dados['preco_atualizado']:<13.2f} {variacao:+.2f}% {dados['data_compra']:<15}")
        print("=" * 90)

# Função para calcular o valor total do portfólio
def calcular_valor_total(portfolio):
    total = sum(dados['quantidade'] * dados['preco'] for dados in portfolio.values())
    print(f"Valor total do portfólio: R$ {total:.2f}")

# Função para atualizar os preços das ações
def atualizar_precos(portfolio):
    """
    Atualiza os preços de todas as ações
    """
    if not portfolio:
        print("Portfólio vazio. Nada para atualizar.")
    else:
        # Chama a função do módulo api_dados para atualizar os preços
        from api_dados import atualizar_precos as atualizar_api
        atualizar_api(portfolio)

# Função para exibir o menu principal do sistema

def exibir_menu():
    print("\n" + "=" * 40)
    print("Sistema de Gestão de Portfólio de Ações")
    print("=" * 40)
    print("1. Adicionar Ação")
    print("2. Remover Ação")
    print("3. Visualizar Portfólio")
    print("4. Calcular Valor Total do Portfólio")
    print("5. Atualizar preços das Ações")
    print("6. Sair")
    print("=" * 40)

# Função principal que controla o fluxo do programa
def main():
    # Carrega o portfólio salvo
    portfolio = carregar_portfolio()

    while True:
        exibir_menu()
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            adicionar_acao(portfolio)
        elif escolha == '2':
            remover_acao(portfolio)
        elif escolha == '3':
            visualizar_portfolio(portfolio)
        elif escolha == '4':
            calcular_valor_total(portfolio)
        elif escolha == '5':
            atualizar_precos(portfolio)
        elif escolha == '6':
            # Salva o portfólio antes de sair
            salvar_portfolio(portfolio)
            print("Saindo do sistema. Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")

# Função para adicionar uma ação ao portfólio
def adicionar_acao(portfolio):
    ticker = input("Digite o ticker da ação: ").upper() # Converte o ticker para maiúsculas

    # Verifica se a ação já existe no portfólio
    if ticker in portfolio:
        print(f"Ação {ticker} já existe no portfólio.")
        return # Sai da função se a ação já existe
    
    # Solicita a quantidade de ações
    quantidade = int(input("Digite a quantidade de ações: "))

    preco = float(input("Digite o preço da ação: "))

    # Utiliza a data atual para registrar a compra
    data_compra = datetime.now().strftime("%Y-%m-%d")

    # Armazena os dados da ação no portfólio
    portfolio[ticker] = {
        "quantidade": quantidade,
        "preco": preco,
        "data_compra": data_compra,
        "preco_atualizado": preco # Inicialmente, o preço atualizado é o mesmo do preço de compra
    }

    print(f"Ação {ticker} adicionada ao portfólio!")

    # Função para vizualizar o portfólio
def visualizar_portfolio(portfolio):
    if not portfolio:
        print("Portfólio vazio.")
    else:
        print("\n" + "=" * 70)
        print(f"{'TICKER':<8} {'QTD':<10} {'PREÇO COMPRA':<15} {'DATA COMPRA':<20} {'PREÇO ATUAL':<15}") # Cabeçalho formatado
        print("=" * 70)
        for ticker, dados in portfolio.items(): # Itera sobre as ações no portfólio
            print(f"{ticker:<8} {dados['quantidade']:<10} R$ {dados['preco']:<13.2f} {dados['data_compra']:<20} R$ {dados['preco_atualizado']:<13.2f}")

# Executa o programa principal
if __name__ == "__main__": # Chama a função principal
    main()            