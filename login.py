import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from conexao import conexaoDB
from home import Home

db = conexaoDB()

class Login(tb.Window):
    def __init__(self):
        super().__init__(themename="cyborg")
        self.title("Login - Sistema de Estacionamento")
        self.geometry("400x520")
        self.resizable(False, False)

        # Espaço reservado para inserir uma imagem ou logotipo depois.
        area_imagem = tb.Frame(self, height=115)
        area_imagem.pack(fill=X, padx=35, pady=(25, 10))
        area_imagem.pack_propagate(False)

        tb.Label(self, text="Sistema de Estacionamento",
                 font=("Segoe UI", 19, "bold"), bootstyle="primary").pack(pady=(8, 5))
        tb.Label(self, text="Acesse com seu usuário",
                 bootstyle="secondary").pack(pady=(0, 25))

        tb.Label(self, text="Usuário").pack(anchor=W, padx=55)
        self.entry_login = tb.Entry(self)
        self.entry_login.pack(fill=X, padx=55, pady=(4, 14))

        tb.Label(self, text="Senha").pack(anchor=W, padx=55)
        self.entry_senha = tb.Entry(self, show="*")
        self.entry_senha.pack(fill=X, padx=55, pady=(4, 22))
        self.entry_senha.bind("<Return>", lambda evento: self.entrar())

        tb.Button(self, text="Entrar", bootstyle="primary",
                  command=self.entrar).pack(fill=X, padx=55, ipady=6)
        self.entry_login.focus()

    def entrar(self):
        con = db.conectar()
        if con is None:
            messagebox.showerror("Erro", "Não foi possível conectar ao banco.")
            return
        try:
            cur = con.cursor()
            cur.execute(
                "SELECT nome FROM usuario WHERE login=%s AND senha=%s",
                (self.entry_login.get(), self.entry_senha.get())
            )
            usuario = cur.fetchone()
        except Exception as erro:
            messagebox.showerror("Erro", str(erro))
            return
        finally:
            con.close()

        if usuario:
            self.withdraw()
            Home(self, usuario[0])
        else:
            messagebox.showwarning("Atenção", "Usuário ou senha inválidos!")
