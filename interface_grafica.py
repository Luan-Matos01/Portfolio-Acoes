# Importação das funções do módulo interface_grafica
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# Importação das funções dos módulos
from gerenciar_dados import salvar_portfolio, carregar_portfolio
from api_dados import atualizar_precos


class PortfolioApp:
    """
    Classe principal da aplicação gráfica
    """

    def __init__(self, root):
        """
        Inicializa a janela principal e seus componentes
        """
        self.root = root
        self.root.title("Gerenciador de Portfólio de Ações")
        self.root.geometry("1000x650")
        self.root.resizable(False, False)
    
        # Carrega o portfólio salvo
        self.portfolio = carregar_portfolio()
    
        # Cria os componentes da interface
        self.criar_interface()
    
    def criar_interface(self):
        """
        Cria todos os componentes visuais da interface gráfica
        """
        # Frame superior para inputs
        frame_superior = tk.Frame(self.root)
        frame_superior.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)

        # Titulo
        titulo = tk.Label(frame_superior, text="Gerenciador de Portfólio de Ações", 
                         font=("Helvetica", 16, "bold"))
        titulo.pack()

        # Frame para entrada de dados
        frame_entrada = ttk.LabelFrame(frame_superior, text="Adicionar Ação", padding=10)
        frame_entrada.pack(fill=tk.X, pady=10)

        # Label e Entrada para Ticker
        ttk.Label(frame_entrada, text="Ticker:").grid(row=0, column=0, padx=5)
        self.entrada_ticker = ttk.Entry(frame_entrada, width=10)
        self.entrada_ticker.grid(row=0, column=1, padx=5)

        # Label e entrada de quantidade
        ttk.Label(frame_entrada, text="Quantidade:").grid(row=0, column=2, padx=5)
        self.entrada_quantidade = ttk.Entry(frame_entrada, width=10)
        self.entrada_quantidade.grid(row=0, column=3, padx=5)

        # Label e entrada de preço
        ttk.Label(frame_entrada, text="Preço:").grid(row=0, column=4, padx=5)
        self.entrada_preco = ttk.Entry(frame_entrada, width=10)
        self.entrada_preco.grid(row=0, column=5, padx=5)

        # Botão para adicionar ação
        self.botao_adicionar = ttk.Button(frame_entrada, text="Adicionar Ação", 
                                         command=self.adicionar_acao_gui)
        self.botao_adicionar.grid(row=0, column=6, padx=5)

        # Frame para botões de ações
        frame_botoes = tk.Frame(frame_superior)
        frame_botoes.pack(fill=tk.X, pady=10)

        # Botão para Remover Ação
        self.botao_remover = ttk.Button(frame_botoes, text="Remover Ação Selecionada", 
                                       command=self.remover_acao_gui)
        self.botao_remover.pack(side=tk.LEFT, padx=5)

        # Botão para Atualizar Preços
        self.botao_atualizar = ttk.Button(frame_botoes, text="Atualizar Preços (API)", 
                                         command=self.atualizar_precos_gui)
        self.botao_atualizar.pack(side=tk.LEFT, padx=5)

        # Botão para calcular total
        self.botao_total = ttk.Button(frame_botoes, text="Calcular Total", 
                                     command=self.calcular_total_gui)
        self.botao_total.pack(side=tk.LEFT, padx=5)

        # Frame para a tabela
        frame_tabela = ttk.LabelFrame(self.root, text="Portfólio de Ações", padding=10)
        frame_tabela.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Criação da tabela (Treeview)
        self.colunas = ("Ticker", "Quantidade", "Preço de Compra", "Preço Atual", "Variação", "Data")
        self.tabela = ttk.Treeview(frame_tabela, columns=self.colunas, height=15)

        # Definição dos cabeçalhos
        self.tabela.column("#0", width=0, stretch=tk.NO)
        self.tabela.column("Ticker", anchor=tk.CENTER, width=80)
        self.tabela.column("Quantidade", anchor=tk.CENTER, width=100)
        self.tabela.column("Preço de Compra", anchor=tk.CENTER, width=120)
        self.tabela.column("Preço Atual", anchor=tk.CENTER, width=120)
        self.tabela.column("Variação", anchor=tk.CENTER, width=100)
        self.tabela.column("Data", anchor=tk.CENTER, width=100)

        # Definição dos headings
        self.tabela.heading("#0", text="", anchor=tk.W)
        self.tabela.heading("Ticker", text="Ticker", anchor=tk.CENTER)
        self.tabela.heading("Quantidade", text="Quantidade", anchor=tk.CENTER)
        self.tabela.heading("Preço de Compra", text="Preço de Compra", anchor=tk.CENTER)
        self.tabela.heading("Preço Atual", text="Preço Atual", anchor=tk.CENTER)
        self.tabela.heading("Variação", text="Variação", anchor=tk.CENTER)
        self.tabela.heading("Data", text="Data", anchor=tk.CENTER)

        # Adiciona scrollbar
        scrollbar = ttk.Scrollbar(frame_tabela, orient=tk.VERTICAL, command=self.tabela.yview)
        self.tabela.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Empacota a tabela
        self.tabela.pack(fill=tk.BOTH, expand=True)

        # Frame inferior para status
        frame_inferior = tk.Frame(self.root)
        frame_inferior.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=10)

        # Label para mostrar valor total
        self.label_total = tk.Label(frame_inferior, text="Valor Total do Portfólio: R$ 0.00", 
                                   font=("Helvetica", 12, "bold"))
        self.label_total.pack(side=tk.LEFT)

        # Botão Sair
        self.botao_sair = ttk.Button(frame_inferior, text="Sair", 
                                    command=self.sair_aplicacao)
        self.botao_sair.pack(side=tk.RIGHT)

        # Atualiza a tabela
        self.atualizar_tabela()

    def adicionar_acao_gui(self):
        """
        Adiciona uma ação ao portfólio através da GUI
        """
        try:
            ticker = self.entrada_ticker.get().upper()
            quantidade = int(self.entrada_quantidade.get())
            preco = float(self.entrada_preco.get())

            if not ticker or quantidade <= 0 or preco <= 0:
                messagebox.showerror("Erro", "Por favor, preencha todos os campos corretamente.")
                return
            
            if ticker in self.portfolio:
                messagebox.showerror("Erro", f"Ação {ticker} já existe no portfólio.")
                return
            
            # Adiciona a ação ao portfólio
            data_compra = datetime.now().strftime("%Y-%m-%d")
            self.portfolio[ticker] = {
                "quantidade": quantidade,
                "preco": preco,
                "preco_atualizado": preco,
                "data_compra": data_compra
            }

            # Salva o portfólio atualizado
            salvar_portfolio(self.portfolio)

            # Limpa os campos de entrada
            self.entrada_ticker.delete(0, tk.END)
            self.entrada_quantidade.delete(0, tk.END)
            self.entrada_preco.delete(0, tk.END)

            # Atualiza a tabela
            self.atualizar_tabela()

            messagebox.showinfo("Sucesso", f"Ação {ticker} adicionada ao portfólio.")

        except ValueError:
            messagebox.showerror("Erro", "Informe valores válidos.")

    def remover_acao_gui(self):
        """
        Remove uma ação do portfólio através da GUI
        """
        # Obtém o ticker selecionado na tabela
        selecionado = self.tabela.selection()

        if not selecionado:
            messagebox.showerror("Erro", "Selecione uma ação para remover.")
            return

        # Pega o ticker da linha selecionada
        item = self.tabela.item(selecionado[0])
        ticker = item['values'][0]

        # Confirma a remoção
        if messagebox.askyesno("Confirmar", f"Tem certeza que deseja remover a ação {ticker}?"):
            # Remove a ação do portfólio
            if ticker in self.portfolio:
                del self.portfolio[ticker]

                # Salva o portfólio atualizado
                salvar_portfolio(self.portfolio)

                # Atualiza a tabela
                self.atualizar_tabela()

                messagebox.showinfo("Sucesso", f"Ação {ticker} removida do portfólio.")
            else:
                messagebox.showerror("Erro", f"Ação {ticker} não encontrada no portfólio.")

    def atualizar_precos_gui(self):
        """
        Atualiza os preços das ações via API
        """
        if not self.portfolio:
            messagebox.showwarning("Informação", "O portfólio está vazio.")
            return
        
        messagebox.showinfo("Aguarde", "Atualizando preços das ações...")
        atualizar_precos(self.portfolio)
        salvar_portfolio(self.portfolio)
        self.atualizar_tabela()
        messagebox.showinfo("Sucesso", "Preços atualizados com sucesso.")

    def calcular_total_gui(self):
        """
        Calcula o valor total do portfólio
        """
        total = sum(dados['quantidade'] * dados['preco'] for dados in self.portfolio.values())
        self.label_total.config(text=f"Valor Total do Portfólio: R$ {total:.2f}")

    def atualizar_tabela(self):
        """
        Atualiza a tabela com os dados do portfólio
        """
        # Limpa a tabela
        for item in self.tabela.get_children():
            self.tabela.delete(item)

        # Adiciona os dados do portfólio na tabela
        for ticker, dados in self.portfolio.items():
            variacao = dados.get('variacao', 0)
            self.tabela.insert("", tk.END, values=(
                ticker,
                dados['quantidade'],
                f"R$ {dados['preco']:.2f}",
                f"R$ {dados['preco_atualizado']:.2f}",
                f"{variacao:+.2f}%",
                dados['data_compra']
            ))

        # Atualiza o valor total
        self.calcular_total_gui()

    def sair_aplicacao(self):
        """
        Salva e encerra a aplicação
        """
        salvar_portfolio(self.portfolio)
        messagebox.showinfo("Saindo", "Portfólio salvo. Até mais!")
        self.root.quit()

# Função para iniciar a interface gráfica
def iniciar_interface():
    """
    Cria a janela principal e inicia o loop da interface gráfica
    """
    root = tk.Tk()
    app = PortfolioApp(root)
    root.mainloop()

if __name__ == "__main__":
    iniciar_interface()