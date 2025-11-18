import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import os

class AppPaodeliciaFinal:
    def __init__(self):
        # Cores modernas
        self.cor_primaria = "#2563EB"
        self.cor_secundaria = "#7C3AED"
        self.cor_sucesso = "#10B981"
        self.cor_alerta = "#EF4444"
        self.cor_fundo = "#F8FAFC"
        self.cor_card = "#FFFFFF"
        self.cor_texto = "#1E293B"
        
        self.janela = tk.Tk()
        self.janela.title("🍞 Pão Delícia")
        self.janela.geometry("1100x700")
        self.janela.configure(bg=self.cor_fundo)
        
        # Dados iniciais
        self.estoque_produtos = {
            'pao_simples': 0,
            'pao_recheado_requeijao': 0,
            'pao_recheado_frango': 0, 
            'pao_recheado_atum': 0
        }
        
        # Histórico de alterações de estoque
        self.historico_estoque = []
        
        self.vendas = []
        self.carrinho = []
        self.quantidades_produtos = {}
        
        # Configurar interface
        self.criar_header()
        self.criar_abas()
        
    def criar_header(self):
        """Cabeçalho moderno"""
        header = tk.Frame(self.janela, bg=self.cor_primaria, height=70)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text="🍞 PÃO DELÍCIA", 
                font=('Arial', 20, 'bold'), 
                bg=self.cor_primaria, fg='white').pack(side='left', padx=20)
        
        self.label_data = tk.Label(header, 
                                  text=datetime.now().strftime("%d/%m/%Y %H:%M"),
                                  font=('Arial', 10),
                                  bg=self.cor_primaria, fg='white')
        self.label_data.pack(side='right', padx=20)
        
    def criar_abas(self):
        """Cria abas principais"""
        self.notebook = ttk.Notebook(self.janela)
        
        # Abas
        self.criar_aba_vendas()
        self.criar_aba_estoque()
        self.criar_aba_relatorios()
        
        self.notebook.pack(fill='both', expand=True, padx=20, pady=10)
    
    def criar_aba_vendas(self):
        """Aba de vendas interativa"""
        self.aba_vendas = tk.Frame(self.notebook, bg=self.cor_fundo)
        self.notebook.add(self.aba_vendas, text="🛒 VENDAS")
        
        # Layout principal
        main_frame = tk.Frame(self.aba_vendas, bg=self.cor_fundo)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Coluna esquerda - Produtos
        coluna_esquerda = tk.Frame(main_frame, bg=self.cor_fundo)
        coluna_esquerda.pack(side='left', fill='both', expand=True)
        
        tk.Label(coluna_esquerda, text="SELECIONE OS PRODUTOS", 
                font=('Arial', 16, 'bold'), bg=self.cor_fundo, 
                fg=self.cor_texto).pack(anchor='w', pady=(0, 20))
        
        # Frame para os cards de produtos
        self.produtos_frame_vendas = tk.Frame(coluna_esquerda, bg=self.cor_fundo)
        self.produtos_frame_vendas.pack(fill='both', expand=True)
        
        self.criar_grid_produtos_vendas()
        
        # Coluna direita - Carrinho
        coluna_direita = tk.Frame(main_frame, bg=self.cor_fundo, width=350)
        coluna_direita.pack(side='right', fill='y', padx=(20, 0))
        coluna_direita.pack_propagate(False)
        
        self.criar_carrinho(coluna_direita)
    
    def criar_grid_produtos_vendas(self):
        """Cria grid de produtos na aba de vendas"""
        # Limpar frame anterior
        for widget in self.produtos_frame_vendas.winfo_children():
            widget.destroy()
        
        self.produtos_vendas = [
            {
                "nome": "Pão Simples",
                "codigo": "pao_simples",
                "preco_unitario": 2.50,
                "preco_promocao": 10.00,
                "quantidade_promocao": 5,
                "cor": "#3B82F6",
                "icone": "🍞"
            },
            {
                "nome": "Pão Requeijão", 
                "codigo": "pao_recheado_requeijao",
                "preco_unitario": 4.00,
                "preco_promocao": 7.00,
                "quantidade_promocao": 2,
                "cor": "#8B5CF6",
                "icone": "🧀"
            },
            {
                "nome": "Pão Frango",
                "codigo": "pao_recheado_frango", 
                "preco_unitario": 4.00,
                "preco_promocao": 7.00,
                "quantidade_promocao": 2,
                "cor": "#EF4444",
                "icone": "🍗"
            },
            {
                "nome": "Pão Atum",
                "codigo": "pao_recheado_atum",
                "preco_unitario": 4.00, 
                "preco_promocao": 7.00,
                "quantidade_promocao": 2,
                "cor": "#10B981",
                "icone": "🐟"
            }
        ]
        
        # Dicionário para armazenar os labels de estoque da aba de vendas
        self.labels_estoque_vendas = {}
        
        for i, produto in enumerate(self.produtos_vendas):
            row = i // 2
            col = i % 2
            self.criar_card_produto_vendas(self.produtos_frame_vendas, produto, row, col)
    
    def criar_card_produto_vendas(self, parent, produto, row, col):
        """Cria card para cada produto na aba de vendas"""
        card = tk.Frame(parent, bg='white', relief='raised', bd=2)
        card.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
        
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)
        
        # Header
        header = tk.Frame(card, bg=produto['cor'], height=60)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text=produto['icone'], font=('Arial', 16),
                bg=produto['cor'], fg=self.cor_texto).pack(side='left', padx=10)
        
        tk.Label(header, text=produto['nome'], font=('Arial', 12, 'bold'),
                bg=produto['cor'], fg=self.cor_texto).pack(side='left')
        
        # Corpo
        body = tk.Frame(card, bg='white', padx=15, pady=10)
        body.pack(fill='both', expand=True)
        
        # Preços
        tk.Label(body, text=f"Unitário: R$ {produto['preco_unitario']:.2f}",
                font=('Arial', 9), bg='white').pack(anchor='w')
        
        tk.Label(body, text=f"Promoção: {produto['quantidade_promocao']} por R$ {produto['preco_promocao']:.2f}",
                font=('Arial', 9), bg='white', fg=self.cor_secundaria).pack(anchor='w')
        
        # Estoque (AGORA ATUALIZÁVEL DINAMICAMENTE)
        label_estoque = tk.Label(body, text=f"Estoque: {self.estoque_produtos[produto['codigo']]}",
                font=('Arial', 9), bg='white', fg='#666')
        label_estoque.pack(anchor='w', pady=(5,0))
        
        # Guardar referência do label para atualização
        self.labels_estoque_vendas[produto['codigo']] = label_estoque
        
        # Controles
        controles_frame = tk.Frame(body, bg='white')
        controles_frame.pack(fill='x', pady=10)
        
        # Quantidade
        self.quantidades_produtos[produto['codigo']] = tk.IntVar(value=1)
        
        tk.Label(controles_frame, text="Qtd:", font=('Arial', 9), bg='white').pack(side='left')
        
        tk.Button(controles_frame, text="-", font=('Arial', 10),
                 command=lambda: self.alterar_quantidade(produto['codigo'], -1, produto)).pack(side='left', padx=2)
        
        label_qtd = tk.Label(controles_frame, textvariable=self.quantidades_produtos[produto['codigo']],
                           font=('Arial', 10), bg='white', width=3)
        label_qtd.pack(side='left')
        
        tk.Button(controles_frame, text="+", font=('Arial', 10),
                 command=lambda: self.alterar_quantidade(produto['codigo'], 1, produto)).pack(side='left', padx=2)
        
        # Tipo venda
        tipo_frame = tk.Frame(body, bg='white')
        tipo_frame.pack(fill='x', pady=5)
        
        tipo_var = tk.StringVar(value="unitario")
        
        tk.Radiobutton(tipo_frame, text="Unitário", variable=tipo_var, value="unitario",
                      bg='white', font=('Arial', 8),
                      command=lambda: self.mostrar_preco_dinamico(produto, tipo_var)).pack(side='left')
        tk.Radiobutton(tipo_frame, text="Promoção", variable=tipo_var, value="promocao",
                      bg='white', font=('Arial', 8),
                      command=lambda: self.mostrar_preco_dinamico(produto, tipo_var)).pack(side='left', padx=10)
        
        # Label para mostrar preço dinâmico - CORRIGIDO
        label_preco_dinamico = tk.Label(body, text="", 
                                       font=('Arial', 9, 'bold'), bg='white', fg=self.cor_primaria)
        label_preco_dinamico.pack(pady=5)
        
        # Botão adicionar
        tk.Button(body, text="Adicionar ao Carrinho", 
                 bg=self.cor_primaria, fg='white', font=('Arial', 9),
                 command=lambda: self.adicionar_carrinho(produto, tipo_var.get())).pack(fill='x', pady=5)
        
        # Guardar referências para atualização dinâmica
        produto['label_preco'] = label_preco_dinamico
        produto['tipo_var'] = tipo_var
        
        # Inicializar preço dinâmico - CORRIGIDO
        self.mostrar_preco_dinamico(produto, tipo_var)
    
    def mostrar_preco_dinamico(self, produto, tipo_var):
        """Mostra preço dinâmico baseado no tipo de venda selecionado - CORRIGIDO"""
        quantidade = self.quantidades_produtos[produto['codigo']].get()
        tipo_venda = tipo_var.get()
        
        # CALCULAR PREÇO CORRETAMENTE usando os dados do produto
        if tipo_venda == "promocao":
            if produto['codigo'] == 'pao_simples':
                # Pão simples: 5 por R$ 10,00
                if quantidade >= 5:
                    pacotes = quantidade // 5
                    avulsos = quantidade % 5
                    preco = (pacotes * produto['preco_promocao']) + (avulsos * produto['preco_unitario'])
                    texto = f"Promoção: {pacotes}p + {avulsos}a = R$ {preco:.2f}"
                else:
                    preco = quantidade * produto['preco_unitario']
                    texto = f"Unitário: R$ {preco:.2f} (mín. 5 pães)"
            else:
                # Pães recheados: 2 por R$ 7,00
                if quantidade >= 2:
                    pares = quantidade // 2
                    avulsos = quantidade % 2
                    preco = (pares * produto['preco_promocao']) + (avulsos * produto['preco_unitario'])
                    texto = f"Promoção: {pares} par + {avulsos} avulso = R$ {preco:.2f}"
                else:
                    preco = quantidade * produto['preco_unitario']
                    texto = f"Unitário: R$ {preco:.2f} (mín. 2 pães)"
        else:
            # Venda unitária
            preco = quantidade * produto['preco_unitario']
            texto = f"Unitário: R$ {preco:.2f}"
        
        # Atualizar o label de preço
        produto['label_preco'].config(text=texto)
    
    def alterar_quantidade(self, codigo, delta, produto):
        """Altera quantidade do produto e atualiza preço dinâmico"""
        atual = self.quantidades_produtos[codigo].get()
        novo = max(1, atual + delta)
        self.quantidades_produtos[codigo].set(novo)
        
        # Atualizar preço dinâmico
        self.mostrar_preco_dinamico(produto, produto['tipo_var'])
    
    def atualizar_estoque_vendas(self):
        """ATUALIZA o estoque na aba de vendas quando muda na aba de estoque"""
        for codigo, label in self.labels_estoque_vendas.items():
            if codigo in self.estoque_produtos:
                label.config(text=f"Estoque: {self.estoque_produtos[codigo]}")
    
    def adicionar_carrinho(self, produto, tipo_venda):
        """Adiciona produto ao carrinho"""
        quantidade = self.quantidades_produtos[produto['codigo']].get()
        
        # Verificar estoque ATUALIZADO
        if self.estoque_produtos[produto['codigo']] < quantidade:
            messagebox.showerror("Erro", f"Estoque insuficiente! Disponível: {self.estoque_produtos[produto['codigo']]}")
            return
        
        # Calcular preço - CORRIGIDO para usar dados reais do produto
        if tipo_venda == "promocao":
            if produto['codigo'] == 'pao_simples':
                if quantidade >= 5:
                    pacotes = quantidade // 5
                    avulsos = quantidade % 5
                    preco = (pacotes * produto['preco_promocao']) + (avulsos * produto['preco_unitario'])
                    descricao = f"{produto['nome']} ({pacotes}p+{avulsos}a)"
                else:
                    preco = quantidade * produto['preco_unitario']
                    descricao = f"{produto['nome']} ({quantidade}a)"
            else:
                if quantidade >= 2:
                    pares = quantidade // 2
                    avulsos = quantidade % 2
                    preco = (pares * produto['preco_promocao']) + (avulsos * produto['preco_unitario'])
                    descricao = f"{produto['nome']} ({pares}par+{avulsos}a)"
                else:
                    preco = quantidade * produto['preco_unitario']
                    descricao = f"{produto['nome']} ({quantidade}a)"
        else:
            preco = quantidade * produto['preco_unitario']
            descricao = f"{produto['nome']} ({quantidade}u)"
        
        item = {
            'produto': produto['codigo'],
            'nome': descricao,
            'quantidade': quantidade,
            'preco': preco,
            'tipo': tipo_venda,
            'icone': produto['icone']
        }
        
        self.carrinho.append(item)
        self.atualizar_carrinho()
        
        # Resetar quantidade
        self.quantidades_produtos[produto['codigo']].set(1)
        self.mostrar_preco_dinamico(produto, produto['tipo_var'])
    
    def criar_carrinho(self, parent):
        """Cria seção do carrinho"""
        carrinho_frame = tk.Frame(parent, bg='white', relief='raised', bd=2)
        carrinho_frame.pack(fill='both', expand=True)
        
        # Header
        header = tk.Frame(carrinho_frame, bg=self.cor_secundaria, height=50)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text="🛒 CARRINHO", font=('Arial', 12, 'bold'),
                bg=self.cor_secundaria, fg=self.cor_texto).pack(pady=10)
        
        # Lista de itens
        self.lista_carrinho = tk.Frame(carrinho_frame, bg='white')
        self.lista_carrinho.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Total
        self.label_total = tk.Label(carrinho_frame, text="Total: R$ 0,00", 
                                   font=('Arial', 14, 'bold'), bg='#F8FAFC')
        self.label_total.pack(fill='x', pady=10)
        
        # Botões
        botoes_frame = tk.Frame(carrinho_frame, bg='white')
        botoes_frame.pack(fill='x', pady=10)
        
        tk.Button(botoes_frame, text="Limpar", 
                 command=self.limpar_carrinho).pack(side='left', padx=10)
        
        self.btn_finalizar = tk.Button(botoes_frame, text="Finalizar Venda", 
                                      bg=self.cor_sucesso, fg='white',
                                      command=self.finalizar_venda)
        self.btn_finalizar.pack(side='right', padx=10)
        
        self.mostrar_carrinho_vazio()
    
    def atualizar_carrinho(self):
        """Atualiza a exibição do carrinho"""
        for widget in self.lista_carrinho.winfo_children():
            widget.destroy()
        
        if not self.carrinho:
            self.mostrar_carrinho_vazio()
            self.btn_finalizar.config(state='disabled')
            self.label_total.config(text="Total: R$ 0,00")
            return
        
        total = 0
        for i, item in enumerate(self.carrinho):
            item_frame = tk.Frame(self.lista_carrinho, bg='#F8FAFC')
            item_frame.pack(fill='x', pady=2)
            
            tk.Label(item_frame, text=item['icone'], font=('Arial', 12),
                    bg='#F8FAFC').pack(side='left', padx=5)
            
            tk.Label(item_frame, text=item['nome'], font=('Arial', 9),
                    bg='#F8FAFC', anchor='w').pack(side='left', fill='x', expand=True)
            
            tk.Label(item_frame, text=f"R$ {item['preco']:.2f}", 
                    font=('Arial', 9, 'bold'), bg='#F8FAFC').pack(side='right', padx=5)
            
            tk.Button(item_frame, text="X", font=('Arial', 8),
                     command=lambda idx=i: self.remover_item(idx)).pack(side='right', padx=2)
            
            total += item['preco']
        
        self.label_total.config(text=f"Total: R$ {total:.2f}")
        self.btn_finalizar.config(state='normal')
    
    def mostrar_carrinho_vazio(self):
        """Mostra carrinho vazio"""
        tk.Label(self.lista_carrinho, text="Carrinho vazio", 
                font=('Arial', 10), bg='white', fg='#666').pack(pady=20)
    
    def remover_item(self, index):
        """Remove item do carrinho"""
        self.carrinho.pop(index)
        self.atualizar_carrinho()
    
    def limpar_carrinho(self):
        """Limpa carrinho"""
        self.carrinho.clear()
        self.atualizar_carrinho()
    
    def finalizar_venda(self):
        """Finaliza venda"""
        if not self.carrinho:
            return
        
        total = sum(item['preco'] for item in self.carrinho)
        
        # Verificar estoque
        for item in self.carrinho:
            if self.estoque_produtos[item['produto']] < item['quantidade']:
                messagebox.showerror("Erro", f"Estoque insuficiente para {item['nome']}!")
                return
        
        # Registrar venda
        venda = {
            'data': datetime.now().strftime("%d/%m/%Y %H:%M"),
            'itens': self.carrinho.copy(),
            'total': total
        }
        self.vendas.append(venda)
        
        # Atualizar estoque
        for item in self.carrinho:
            self.estoque_produtos[item['produto']] -= item['quantidade']
        
        messagebox.showinfo("Sucesso", f"Venda finalizada!\nTotal: R$ {total:.2f}")
        self.limpar_carrinho()
        
        # Atualizar estoque na aba de vendas
        self.atualizar_estoque_vendas()
    
    def criar_aba_estoque(self):
        """Aba de estoque funcional"""
        self.aba_estoque = tk.Frame(self.notebook, bg=self.cor_fundo)
        self.notebook.add(self.aba_estoque, text="📦 ESTOQUE")
        
        tk.Label(self.aba_estoque, text="CONTROLE DE ESTOQUE", 
                font=('Arial', 16, 'bold'), bg=self.cor_fundo).pack(pady=20)
        
        # Botão para limpar estoque
        botoes_superiores = tk.Frame(self.aba_estoque, bg=self.cor_fundo)
        botoes_superiores.pack(pady=10)
        
        tk.Button(botoes_superiores, text="🗑️ Limpar Todo o Estoque", 
                 bg=self.cor_alerta, fg='white', font=('Arial', 10),
                 command=self.limpar_todo_estoque).pack(side='left', padx=10)
        
        main_frame = tk.Frame(self.aba_estoque, bg=self.cor_fundo)
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        produtos = [
            {"nome": "Pão Simples", "codigo": "pao_simples", "icone": "🍞"},
            {"nome": "Pão Requeijão", "codigo": "pao_recheado_requeijao", "icone": "🧀"},
            {"nome": "Pão Frango", "codigo": "pao_recheado_frango", "icone": "🍗"},
            {"nome": "Pão Atum", "codigo": "pao_recheado_atum", "icone": "🐟"}
        ]
        
        self.entries_estoque = {}
        
        for produto in produtos:
            card = tk.Frame(main_frame, bg='white', relief='raised', bd=1, pady=10)
            card.pack(fill='x', pady=5, padx=10)
            
            # Info produto
            info_frame = tk.Frame(card, bg='white')
            info_frame.pack(fill='x', padx=15)
            
            tk.Label(info_frame, text=produto['icone'], font=('Arial', 14),
                    bg='white').pack(side='left')
            
            tk.Label(info_frame, text=produto['nome'], font=('Arial', 11, 'bold'),
                    bg='white').pack(side='left', padx=10)
            
            # Controles
            controles_frame = tk.Frame(card, bg='white')
            controles_frame.pack(fill='x', padx=15, pady=5)
            
            tk.Label(controles_frame, text="Estoque:", font=('Arial', 9),
                    bg='white').pack(side='left')
            
            entry = tk.Entry(controles_frame, font=('Arial', 10), width=8)
            entry.insert(0, str(self.estoque_produtos[produto['codigo']]))
            entry.pack(side='left', padx=5)
            
            self.entries_estoque[produto['codigo']] = entry
            
            tk.Button(controles_frame, text="Atualizar", font=('Arial', 9),
                     command=lambda p=produto: self.atualizar_estoque(p)).pack(side='left', padx=5)
            
            # Status
            status_frame = tk.Frame(card, bg='white')
            status_frame.pack(fill='x', padx=15)
            
            self.atualizar_status_estoque(produto['codigo'], status_frame)
    
    def atualizar_estoque(self, produto):
        """Atualiza estoque E ATUALIZA ABA DE VENDAS"""
        try:
            nova_qtd = int(self.entries_estoque[produto['codigo']].get())
            if nova_qtd < 0:
                messagebox.showerror("Erro", "Quantidade não pode ser negativa!")
                return
            
            # Registrar alteração no histórico
            alteracao = {
                'data': datetime.now().strftime("%d/%m/%Y %H:%M"),
                'produto': produto['codigo'],
                'nome': produto['nome'],
                'quantidade_anterior': self.estoque_produtos[produto['codigo']],
                'quantidade_nova': nova_qtd,
                'diferenca': nova_qtd - self.estoque_produtos[produto['codigo']]
            }
            self.historico_estoque.append(alteracao)
            
            self.estoque_produtos[produto['codigo']] = nova_qtd
            
            # Atualizar status
            for widget in self.entries_estoque[produto['codigo']].master.winfo_children():
                if isinstance(widget, tk.Frame):
                    self.atualizar_status_estoque(produto['codigo'], widget)
                    break
            
            # ATUALIZAR ABA DE VENDAS TAMBÉM!
            self.atualizar_estoque_vendas()
            
            messagebox.showinfo("Sucesso", f"Estoque de {produto['nome']} atualizado!")
            
        except ValueError:
            messagebox.showerror("Erro", "Digite um número válido!")
    
    def limpar_todo_estoque(self):
        """LIMPA todo o estoque"""
        if messagebox.askyesno("Confirmar", "Tem certeza que deseja limpar TODO o estoque?\nEsta ação não pode ser desfeita!"):
            for codigo in self.estoque_produtos:
                self.estoque_produtos[codigo] = 0
                if codigo in self.entries_estoque:
                    self.entries_estoque[codigo].delete(0, tk.END)
                    self.entries_estoque[codigo].insert(0, "0")
            
            # Atualizar aba de vendas
            self.atualizar_estoque_vendas()
            
            messagebox.showinfo("Sucesso", "Todo o estoque foi limpo!")
    
    def atualizar_status_estoque(self, codigo, parent):
        """Atualiza status do estoque"""
        for widget in parent.winfo_children():
            widget.destroy()
        
        qtd = self.estoque_produtos[codigo]

    
    def criar_aba_relatorios(self):
        """Aba de relatórios MELHORADA com histórico de estoque"""
        aba_relatorios = tk.Frame(self.notebook, bg=self.cor_fundo)
        self.notebook.add(aba_relatorios, text="📊 RELATÓRIOS")
        
        tk.Label(aba_relatorios, text="RELATÓRIOS DETALHADOS", 
                font=('Arial', 16, 'bold'), bg=self.cor_fundo).pack(pady=20)
        
        # Botões de controle
        botoes_controle = tk.Frame(aba_relatorios, bg=self.cor_fundo)
        botoes_controle.pack(pady=10)
        
        tk.Button(botoes_controle, text="🔄 Atualizar Relatórios", 
                 command=self.atualizar_relatorios).pack(side='left', padx=5)
        
        tk.Button(botoes_controle, text="💾 Salvar Relatório", 
                 bg=self.cor_sucesso, fg='white',
                 command=self.salvar_relatorio).pack(side='left', padx=5)
        
        tk.Button(botoes_controle, text="🗑️ Limpar Vendas de Hoje", 
                 bg=self.cor_alerta, fg='white',
                 command=self.limpar_vendas_hoje).pack(side='left', padx=5)
        
        # Frame para métricas
        metrics_frame = tk.Frame(aba_relatorios, bg=self.cor_fundo)
        metrics_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Criar cards de métricas
        self.card_vendas = self.criar_card_metrica(metrics_frame, "VENDAS HOJE", "R$ 0,00", "0 vendas", 0, 0)
        self.card_top = self.criar_card_metrica(metrics_frame, "TOP PRODUTO", "Nenhum", "0 unidades", 0, 1)
        self.card_alertas = self.criar_card_metrica(metrics_frame, "ALERTAS", "0 produtos", "estoque baixo", 1, 0)
        self.card_ticket = self.criar_card_metrica(metrics_frame, "TICKET MÉDIO", "R$ 0,00", "por venda", 1, 1)
        
        # Notebook para detalhes
        detalhes_notebook = ttk.Notebook(aba_relatorios)
        detalhes_notebook.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Aba de vendas por produto
        aba_vendas_detalhes = tk.Frame(detalhes_notebook, bg=self.cor_fundo)
        detalhes_notebook.add(aba_vendas_detalhes, text="Vendas por Produto")
        
        tk.Label(aba_vendas_detalhes, text="VENDAS POR PRODUTO (HOJE)", 
                font=('Arial', 12, 'bold'), bg=self.cor_fundo).pack(anchor='w', pady=10)
        
        self.texto_vendas_detalhes = tk.Text(aba_vendas_detalhes, height=8, font=('Arial', 9))
        scrollbar_vendas = tk.Scrollbar(aba_vendas_detalhes, command=self.texto_vendas_detalhes.yview)
        self.texto_vendas_detalhes.config(yscrollcommand=scrollbar_vendas.set)
        
        self.texto_vendas_detalhes.pack(side='left', fill='both', expand=True, padx=10)
        scrollbar_vendas.pack(side='right', fill='y')
        
        # Aba de histórico de estoque
        aba_estoque_detalhes = tk.Frame(detalhes_notebook, bg=self.cor_fundo)
        detalhes_notebook.add(aba_estoque_detalhes, text="Histórico de Estoque")
        
        tk.Label(aba_estoque_detalhes, text="ALTERAÇÕES DE ESTOQUE", 
                font=('Arial', 12, 'bold'), bg=self.cor_fundo).pack(anchor='w', pady=10)
        
        self.texto_estoque_detalhes = tk.Text(aba_estoque_detalhes, height=8, font=('Arial', 9))
        scrollbar_estoque = tk.Scrollbar(aba_estoque_detalhes, command=self.texto_estoque_detalhes.yview)
        self.texto_estoque_detalhes.config(yscrollcommand=scrollbar_estoque.set)
        
        self.texto_estoque_detalhes.pack(side='left', fill='both', expand=True, padx=10)
        scrollbar_estoque.pack(side='right', fill='y')
        
        metrics_frame.grid_rowconfigure(0, weight=1)
        metrics_frame.grid_rowconfigure(1, weight=1)
        metrics_frame.grid_columnconfigure(0, weight=1)
        metrics_frame.grid_columnconfigure(1, weight=1)
        
        self.atualizar_relatorios()
    
    def criar_card_metrica(self, parent, titulo, valor, subtitulo, row, col):
        """Cria card de métrica"""
        card = tk.Frame(parent, bg='white', relief='raised', bd=1)
        card.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
        
        tk.Label(card, text=titulo, font=('Arial', 11, 'bold'),
                bg='white').pack(pady=5)
        
        label_valor = tk.Label(card, text=valor, font=('Arial', 14, 'bold'),
                              bg='white', fg=self.cor_primaria)
        label_valor.pack()
        
        label_sub = tk.Label(card, text=subtitulo, font=('Arial', 9),
                            bg='white', fg='#666')
        label_sub.pack(pady=5)
        
        return {'valor': label_valor, 'subtitulo': label_sub}
    
    def atualizar_relatorios(self):
        """Atualiza relatórios com DETALHES POR PRODUTO e HISTÓRICO DE ESTOQUE"""
        hoje = datetime.now().strftime("%d/%m/%Y")
        
        # Vendas de hoje
        vendas_hoje = [v for v in self.vendas if v['data'].startswith(hoje)]
        total_hoje = sum(v['total'] for v in vendas_hoje)
        self.card_vendas['valor'].config(text=f"R$ {total_hoje:.2f}")
        self.card_vendas['subtitulo'].config(text=f"{len(vendas_hoje)} vendas")
        
        # Calcular vendas por produto (DETALHADO)
        vendas_por_produto = {}
        for venda in vendas_hoje:
            for item in venda['itens']:
                if item['produto'] in vendas_por_produto:
                    vendas_por_produto[item['produto']] += item['quantidade']
                else:
                    vendas_por_produto[item['produto']] = item['quantidade']
        
        # Produto mais vendido
        if vendas_por_produto:
            top_produto = max(vendas_por_produto, key=vendas_por_produto.get)
            nomes = {
                'pao_simples': 'Pão Simples',
                'pao_recheado_requeijao': 'Pão Requeijão',
                'pao_recheado_frango': 'Pão Frango',
                'pao_recheado_atum': 'Pão Atum'
            }
            self.card_top['valor'].config(text=nomes.get(top_produto, top_produto))
            self.card_top['subtitulo'].config(text=f"{vendas_por_produto[top_produto]} un")
        
        # Alertas
        alertas = sum(1 for qtd in self.estoque_produtos.values() if qtd <= 10)
        self.card_alertas['valor'].config(text=f"{alertas} produtos")
        
        # Ticket médio
        if vendas_hoje:
            ticket = total_hoje / len(vendas_hoje)
            self.card_ticket['valor'].config(text=f"R$ {ticket:.2f}")
        
        # Atualizar detalhes por produto
        self.atualizar_detalhes_vendas(vendas_por_produto)
        
        # Atualizar histórico de estoque
        self.atualizar_detalhes_estoque()
    
    def atualizar_detalhes_vendas(self, vendas_por_produto):
        """Atualiza detalhes de vendas por produto"""
        self.texto_vendas_detalhes.delete(1.0, tk.END)
        
        if not vendas_por_produto:
            self.texto_vendas_detalhes.insert(tk.END, "Nenhuma venda registrada hoje.\n")
            return
        
        nomes = {
            'pao_simples': 'Pão Simples',
            'pao_recheado_requeijao': 'Pão Requeijão',
            'pao_recheado_frango': 'Pão Frango',
            'pao_recheado_atum': 'Pão Atum'
        }
        
        self.texto_vendas_detalhes.insert(tk.END, "PRODUTO".ljust(20) + "QUANTIDADE".ljust(15) + "ESTOQUE ATUAL\n")
        self.texto_vendas_detalhes.insert(tk.END, "="*50 + "\n")
        
        for produto, quantidade in vendas_por_produto.items():
            nome = nomes.get(produto, produto)
            estoque = self.estoque_produtos[produto]
            linha = f"{nome.ljust(20)}{str(quantidade).ljust(15)}{estoque}\n"
            self.texto_vendas_detalhes.insert(tk.END, linha)
    
    def atualizar_detalhes_estoque(self):
        """Atualiza detalhes do histórico de estoque"""
        self.texto_estoque_detalhes.delete(1.0, tk.END)
        
        if not self.historico_estoque:
            self.texto_estoque_detalhes.insert(tk.END, "Nenhuma alteração de estoque registrada.\n")
            return
        
        nomes = {
            'pao_simples': 'Pão Simples',
            'pao_recheado_requeijao': 'Pão Requeijão',
            'pao_recheado_frango': 'Pão Frango',
            'pao_recheado_atum': 'Pão Atum'
        }
        
        self.texto_estoque_detalhes.insert(tk.END, "DATA".ljust(16) + "PRODUTO".ljust(20) + "ALTERAÇÃO\n")
        self.texto_estoque_detalhes.insert(tk.END, "="*50 + "\n")
        
        # Mostrar últimas 20 alterações
        for alteracao in self.historico_estoque[-20:]:
            nome = nomes.get(alteracao['produto'], alteracao['produto'])
            diferenca = alteracao['diferenca']
            
            if diferenca > 0:
                sinal = f"+{diferenca}"
                cor = "🟢"
            elif diferenca < 0:
                sinal = f"{diferenca}"
                cor = "🔴"
            else:
                sinal = "0"
                cor = "⚪"
            
            linha = f"{alteracao['data'][:16].ljust(16)}{nome.ljust(20)}{cor} {sinal}\n"
            self.texto_estoque_detalhes.insert(tk.END, linha)
    
    def salvar_relatorio(self):
        """SALVA relatório em arquivo de texto com histórico de estoque"""
        try:
            arquivo = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Arquivos de texto", "*.txt"), ("Todos os arquivos", "*.*")],
                title="Salvar relatório como"
            )
            
            if arquivo:
                with open(arquivo, 'w', encoding='utf-8') as f:
                    f.write("="*50 + "\n")
                    f.write("RELATÓRIO COMPLETO - PÃODELÍCIA\n")
                    f.write("="*50 + "\n")
                    f.write(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n")
                    
                    # Vendas de hoje
                    hoje = datetime.now().strftime("%d/%m/%Y")
                    vendas_hoje = [v for v in self.vendas if v['data'].startswith(hoje)]
                    total_hoje = sum(v['total'] for v in vendas_hoje)
                    
                    f.write(f"VENDAS DE HOJE: R$ {total_hoje:.2f} ({len(vendas_hoje)} vendas)\n\n")
                    
                    # Vendas por produto
                    vendas_por_produto = {}
                    for venda in vendas_hoje:
                        for item in venda['itens']:
                            if item['produto'] in vendas_por_produto:
                                vendas_por_produto[item['produto']] += item['quantidade']
                            else:
                                vendas_por_produto[item['produto']] = item['quantidade']
                    
                    if vendas_por_produto:
                        f.write("VENDAS POR PRODUTO (HOJE):\n")
                        f.write("-"*40 + "\n")
                        nomes = {
                            'pao_simples': 'Pão Simples',
                            'pao_recheado_requeijao': 'Pão Requeijão',
                            'pao_recheado_frango': 'Pão Frango',
                            'pao_recheado_atum': 'Pão Atum'
                        }
                        
                        for produto, quantidade in vendas_por_produto.items():
                            nome = nomes.get(produto, produto)
                            f.write(f"{nome}: {quantidade} unidades\n")
                    
                    f.write("\nESTOQUE ATUAL:\n")
                    f.write("-"*40 + "\n")
                    for produto, quantidade in self.estoque_produtos.items():
                        nome = nomes.get(produto, produto)
                        f.write(f"{nome}: {quantidade} unidades\n")
                    
                    # Histórico de alterações de estoque
                    f.write("\nÚLTIMAS ALTERAÇÕES DE ESTOQUE:\n")
                    f.write("-"*40 + "\n")
                    for alteracao in self.historico_estoque[-10:]:
                        nome = nomes.get(alteracao['produto'], alteracao['produto'])
                        sinal = "+" if alteracao['diferenca'] > 0 else ""
                        f.write(f"{alteracao['data']} - {nome}: {sinal}{alteracao['diferenca']}\n")
                
                messagebox.showinfo("Sucesso", f"Relatório salvo em:\n{arquivo}")
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar relatório:\n{str(e)}")
    
    def limpar_vendas_hoje(self):
        """LIMPA vendas do dia atual"""
        hoje = datetime.now().strftime("%d/%m/%Y")
        
        # Manter apenas vendas de outros dias
        self.vendas = [v for v in self.vendas if not v['data'].startswith(hoje)]
        
        messagebox.showinfo("Sucesso", "Vendas de hoje foram limpas!")
        self.atualizar_relatorios()
    
    def executar(self):
        """Inicia aplicação"""
        self.janela.mainloop()

# Executar
if __name__ == "__main__":
    app = AppPaodeliciaFinal()
    app.executar()