
import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from conexao import ConexaoDB
from home import Home
from PIL import Image, ImageTk

db = ConexaoDB(password="root")


class Login(tb.Window):
    def __init__(self):
        super().__init__(themename="united-dark")

        self.title("Login")
        self.geometry("500x580")
        self.resizable(False, False)

        # Centralização da tela
        largura_janela = 500
        altura_janela = 580

        largura_tela = self.winfo_screenwidth()
        altura_tela = self.winfo_screenheight()

        posicao_x = int((largura_tela / 2) - (largura_janela / 2))
        posicao_y = int((altura_tela / 2) - (altura_janela / 2))

        self.geometry(f"{largura_janela}x{altura_janela}+{posicao_x}+{posicao_y}")

        # Imagem
        imagem = Image.open("imagens/logo.png")
        imagem = imagem.resize((400, 200), Image.Resampling.LANCZOS)

        self.icone_estacionamento = ImageTk.PhotoImage(imagem)

        tb.Label(self, image=self.icone_estacionamento).pack(pady=(5, 0))

        # Título
        titulo_frame = tb.Frame(self)
        titulo_frame.pack(pady=(0, 0))

        tb.Label(
            titulo_frame,
            text="Gerenciador",
            font=("Segoe UI", 20, "bold"),
            foreground="#E31B23"
        ).pack(side=LEFT)

        tb.Label(
            titulo_frame,
            text=" de Vagas",
            font=("Segoe UI", 20, "bold"),
            foreground="#FFFFFF"
        ).pack(side=LEFT)

        tb.Label(
            self,
            text="Acesse com seu usuário",
            bootstyle="secondary"
        ).pack(pady=(0, 25))

        # Campo usuário
        tb.Label(self, text="Usuário").pack(anchor=W, padx=50)

        self.entry_login = tb.Entry(self, bootstyle="#E31B23")
        self.entry_login.pack(fill=X, padx=50, pady=(2, 12))

        # Campo senha
        tb.Label(self, text="Senha").pack(anchor=W, padx=50)
        
        self.entry_senha = tb.Entry(self, bootstyle="#FFFFFF")
        self.entry_senha = tb.Entry(self, show="*")
        self.entry_senha.pack(fill=X, padx=50, pady=(2, 20))

        self.entry_senha.bind(
            "<Return>",
            lambda e: self.entrar()
        )

        # Botão entrar
        tb.Button(
            self,
            text="Entrar",
            bootstyle="danger",
            command=self.entrar
        ).pack(fill=X, padx=50, ipady=5)

        self.entry_login.focus()

    # Método de acesso ao sistema
    def entrar(self):
        con = db.conectar()

        if con is None:
            messagebox.showerror(
                "Erro",
                "Falha na conexão com o banco!"
            )
            return

        try:
            cur = con.cursor()

            cur.execute(
                "SELECT nome FROM usuario WHERE login=%s AND senha=%s",
                (self.entry_login.get(), self.entry_senha.get())
            )

            usuario = cur.fetchone()
            cur.close()

        except Exception as e:
            messagebox.showerror("Erro", str(e))
            return

        finally:
            con.close()

        if usuario:
            self.withdraw()
            Home(self, usuario[0])

        else:
            messagebox.showwarning(
                "Atenção",
                "Usuário ou senha inválidos!"
            )
