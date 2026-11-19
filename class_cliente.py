import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from conexao import conexaoDB

db = conexaoDB()

class TelaCliente(tb.Frame):
    def __init__(self, master):
        super().__init__(master)
        tb.Label(self, text="Cadastro de clientes", font=("Segoe UI", 20, "bold"),
                 bootstyle="primary").pack(anchor=W, pady=(0, 15))

        form = tb.Labelframe(self, text="Dados do cliente", padding=18)
        form.pack(fill=X)
        form.columnconfigure(1, weight=1)

        rotulos = ["Nome", "CPF", "Telefone", "Endereço"]
        self.entradas = {}
        for i, rotulo in enumerate(rotulos):
            tb.Label(form, text=rotulo).grid(row=i, column=0, sticky=W, pady=6, padx=(0, 12))
            entrada = tb.Entry(form)
            entrada.grid(row=i, column=1, sticky=EW, pady=6)
            self.entradas[rotulo] = entrada

        self.mensalista = tb.BooleanVar(value=False)
        tb.Checkbutton(form, text="Cliente possui vaga exclusiva mensal",
                       variable=self.mensalista, bootstyle="round-toggle").grid(
                           row=4, column=1, sticky=W, pady=10)

        linha = tb.Frame(form)
        linha.grid(row=5, column=0, columnspan=2, sticky=EW, pady=5)
        tb.Label(linha, text="Número da vaga exclusiva").pack(side=LEFT)
        self.vaga = tb.Entry(linha, width=12)
        self.vaga.pack(side=LEFT, padx=10)
        tb.Label(linha, text="Mensalidade (R$)").pack(side=LEFT, padx=(15, 5))
        self.valor = tb.Entry(linha, width=12)
        self.valor.pack(side=LEFT)

        botoes = tb.Frame(self)
        botoes.pack(pady=15)
        tb.Button(botoes, text="Cadastrar", bootstyle="success",
                  command=self.cadastrar).pack(side=LEFT, padx=5)
        tb.Button(botoes, text="Pesquisar por CPF", bootstyle="info",
                  command=self.pesquisar).pack(side=LEFT, padx=5)
        tb.Button(botoes, text="Limpar", bootstyle="secondary",
                  command=self.limpar).pack(side=LEFT, padx=5)

        tb.Label(self, text="Para vaga exclusiva, informe o número da vaga e a mensalidade.",
                 bootstyle="secondary").pack(anchor=W, pady=5)

    def cadastrar(self):
        nome = self.entradas["Nome"].get().strip()
        cpf = self.entradas["CPF"].get().strip()
        telefone = self.entradas["Telefone"].get().strip()
        endereco = self.entradas["Endereço"].get().strip()
        exclusivo = self.mensalista.get()
        numero_vaga = self.vaga.get().strip() if exclusivo else None
        valor_txt = self.valor.get().strip().replace(",", ".") if exclusivo else None

        if not nome or not cpf or not telefone:
            messagebox.showwarning("Atenção", "Preencha nome, CPF e telefone.")
            return
        if exclusivo and (not numero_vaga or not valor_txt):
            messagebox.showwarning("Atenção", "Informe a vaga e a mensalidade.")
            return
        try:
            valor = float(valor_txt) if exclusivo else None
            if exclusivo and valor <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Atenção", "Informe uma mensalidade válida.")
            return

        con = db.conectar()
        if con is None:
            messagebox.showerror("Erro", "Falha na conexão com o banco.")
            return
        try:
            cur = con.cursor()
            if exclusivo:
                cur.execute("SELECT id FROM cliente WHERE vaga_exclusiva=%s", (numero_vaga,))
                if cur.fetchone():
                    messagebox.showwarning("Atenção", "Essa vaga já está vinculada a outro cliente.")
                    return
            cur.execute(
                """INSERT INTO cliente
                (nome, cpf, telefone, endereco, vaga_exclusiva, mensalidade)
                VALUES (%s,%s,%s,%s,%s,%s)""",
                (nome, cpf, telefone, endereco, numero_vaga, valor)
            )
            con.commit()
            messagebox.showinfo("Sucesso", "Cliente cadastrado!")
            self.limpar()
        except Exception as erro:
            messagebox.showerror("Erro", str(erro))
        finally:
            con.close()

    def pesquisar(self):
        cpf = self.entradas["CPF"].get().strip()
        if not cpf:
            messagebox.showwarning("Atenção", "Informe o CPF.")
            return
        con = db.conectar()
        if con is None:
            messagebox.showerror("Erro", "Falha na conexão com o banco.")
            return
        try:
            cur = con.cursor()
            cur.execute("""SELECT nome, cpf, telefone, endereco, vaga_exclusiva, mensalidade
                           FROM cliente WHERE cpf=%s""", (cpf,))
            cliente = cur.fetchone()
            if not cliente:
                messagebox.showwarning("Atenção", "Cliente não encontrado.")
                return
            for chave, dado in zip(["Nome", "CPF", "Telefone", "Endereço"], cliente[:4]):
                self.entradas[chave].delete(0, END)
                self.entradas[chave].insert(0, dado or "")
            self.mensalista.set(bool(cliente[4]))
            self.vaga.delete(0, END)
            self.vaga.insert(0, cliente[4] or "")
            self.valor.delete(0, END)
            self.valor.insert(0, str(cliente[5] or ""))
        except Exception as erro:
            messagebox.showerror("Erro", str(erro))
        finally:
            con.close()

    def limpar(self):
        for entrada in self.entradas.values():
            entrada.delete(0, END)
        self.mensalista.set(False)
        self.vaga.delete(0, END)
        self.valor.delete(0, END)
