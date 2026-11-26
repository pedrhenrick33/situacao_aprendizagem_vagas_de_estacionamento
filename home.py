
import ttkbootstrap as tb
from ttkbootstrap.constants import *
import tkinter as tk
from PIL import Image, ImageTk
import os

from class_vagas import TelaVagas
from class_cliente import TelaCliente
from class_veiculo import TelaVeiculo
from class_saida import TelaSaida


FONTE = "Segoe UI"
LARGURA = 1200
ALTURA = 720

# Cor cinza da barra lateral e do fundo da logo.
COR_MENU = "#343A40"


class Home(tb.Toplevel):

    def __init__(self, master, usuario):
        super().__init__(master)

        self.master = master
        self.usuario = usuario

        self.title("Sistema de Estacionamento")
        self.geometry(f"{LARGURA}x{ALTURA}")
        self.resizable(False, False)

        self.protocol("WM_DELETE_WINDOW", master.destroy)

        # Menu lateral.
        menu = tk.Frame(
            self,
            bg=COR_MENU,
            width=235
        )
        menu.pack(side=LEFT, fill=Y)
        menu.pack_propagate(False)

        # Espaço da logo.
        logo = tk.Frame(
            menu,
            height=130,
            bg=COR_MENU,
            bd=0
        )
        logo.pack(fill=X, padx=15, pady=10)
        logo.pack_propagate(False)

        # Carrega a logo.
        pasta = os.path.dirname(__file__)

        caminho_logo = os.path.join(
            pasta, "imagens", "logo.png"
        )

        imagem_logo = Image.open(caminho_logo).convert("RGBA")
        imagem_logo = imagem_logo.resize(
            (130, 90),
            Image.Resampling.LANCZOS
        )

        self.logo_img = ImageTk.PhotoImage(imagem_logo)

        tk.Label(
            logo,
            image=self.logo_img,
            bg=COR_MENU,
            bd=0,
            highlightthickness=0
        ).pack(expand=True)

        # Título do menu.
        tb.Label(
            menu,
            text="ESTACIONAMENTO",
            font=(FONTE, 12, "bold"),
            bootstyle="inverse-dark"
        ).pack(pady=(0, 18))

        # Botões do menu.
        self.botao(menu, "Início", self.mostrar_inicio)
        self.botao(menu, "Registrar cliente", self.mostrar_clientes)
        self.botao(menu, "Registrar veículo / entrada", self.mostrar_veiculos)
        self.botao(menu, "Registrar saída", self.mostrar_saidas)
        self.botao(menu, "Mapa de Vagas", self.mostrar_vagas)

        # Usuário conectado.
        tb.Label(
            menu,
            text=f"Usuário: {usuario}",
            bootstyle="inverse-dark",
            font=(FONTE, 10)
        ).pack(side=BOTTOM, pady=10)

        # Botão sair.
        tb.Button(
            menu,
            text="Sair",
            bootstyle="danger-outline",
            command=self.sair
        ).pack(side=BOTTOM, fill=X, padx=12, pady=12)

        # Área principal.
        self.conteudo = tb.Frame(self)
        self.conteudo.pack(side=LEFT, fill=BOTH, expand=True)

        self.mostrar_inicio()

    def botao(self, menu, texto, comando):
        tb.Button(
            menu,
            text=texto,
            bootstyle="light-link",
            command=comando
        ).pack(fill=X, padx=12, pady=5, ipady=7)

    def limpar(self):
        for widget in self.conteudo.winfo_children():
            widget.destroy()

    def mostrar_inicio(self):
        self.limpar()

        pasta = os.path.dirname(__file__)

        caminho_fundo = os.path.join(
            pasta, "imagens", "fundo.png"
        )

        imagem_fundo = Image.open(caminho_fundo)
        imagem_fundo = imagem_fundo.resize((965, 720))

        self.fundo_img = ImageTk.PhotoImage(imagem_fundo)

        fundo = tb.Label(
            self.conteudo,
            image=self.fundo_img
        )

        fundo.place(
            x=0,
            y=0,
            relwidth=1,
            relheight=1
        )

        fundo.lower()

        # Texto de boas-vindas.
        tb.Label(
            self.conteudo,
            text=f"Bem-vindo, {self.usuario}!",
            font=(FONTE, 24, "bold"),
            bootstyle="primary"
        ).pack(
            anchor=W,
            padx=35,
            pady=(40, 10)
        )

        tb.Label(
            self.conteudo,
            text="Gerencie clientes, veículos, entradas e saídas.",
            font=(FONTE, 13)
        ).pack(
            anchor=W,
            padx=35
        )

    def mostrar_clientes(self):
        self.limpar()

        TelaCliente(self.conteudo).pack(
            fill=BOTH,
            expand=True,
            padx=25,
            pady=25
        )

    def mostrar_veiculos(self):
        self.limpar()

        TelaVeiculo(self.conteudo).pack(
            fill=BOTH,
            expand=True,
            padx=25,
            pady=25
        )

    def mostrar_saidas(self):
        self.limpar()

        TelaSaida(self.conteudo).pack(
            fill=BOTH,
            expand=True,
            padx=25,
            pady=25
        )

    def mostrar_vagas(self):
        self.limpar()

        TelaVagas(self.conteudo).pack(
            fill=BOTH,
            expand=True,
            padx=25,
            pady=25
        )

    def sair(self):
        self.master.entry_senha.delete(0, END)
        self.master.deiconify()
        self.destroy()
