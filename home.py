import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os
from class_vagas import TelaVagas
from class_cliente import TelaCliente
from class_veiculo import TelaVeiculo
from class_saida import TelaSaida

FONTE = "Segoe UI"
LARGURA = 1200
ALTURA = 720


class Home(tb.Toplevel):

    def __init__(self, master, usuario):
        super().__init__(master)

        self.master = master
        self.usuario = usuario

        self.title("Sistema de Estacionamento")
        self.geometry(f"{LARGURA}x{ALTURA}")
        self.resizable(False, False)

        self.protocol("WM_DELETE_WINDOW", master.destroy)

        menu = tb.Frame(self, bootstyle="dark", width=235)
        menu.pack(side=LEFT, fill=Y)
        menu.pack_propagate(False)

        # Espaço reservado para a logo do menu.
        logo = tb.Frame(menu, height=110, bootstyle="dark")
        logo.pack(fill=X, padx=15, pady=18)
        logo.pack_propagate(False)

        tb.Label(
            menu,
            text="ESTACIONAMENTO",
            font=(FONTE, 15, "bold"),
            bootstyle="inverse-dark"
        ).pack(pady=(0, 18))

        self.botao(menu, "Início", self.mostrar_inicio)
        self.botao(menu, "Registrar cliente", self.mostrar_clientes)
        self.botao(menu, "Registrar veículo / entrada", self.mostrar_veiculos)
        self.botao(menu, "Registrar saída", self.mostrar_saidas)
        self.botao(menu, "Mapa de Vagas", self.mostrar_vagas)

        tb.Label(
            menu,
            text=f"Usuário: {usuario}",
            bootstyle="inverse-dark",
            font=(FONTE, 10)
        ).pack(side=BOTTOM, pady=10)

        tb.Button(
            menu,
            text="Sair",
            bootstyle="danger-outline",
            command=self.sair
        ).pack(side=BOTTOM, fill=X, padx=12, pady=12)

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

        # Caminho das imagens.
        pasta = os.path.dirname(__file__)

        caminho_fundo = os.path.join(
            pasta, "imagens", "fundo.png"
        )

        caminho_logo = os.path.join(
            pasta, "imagens", "logo.png"
        )

        # Imagem de fundo.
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

        # Logo no canto superior direito.
        imagem_logo = Image.open(caminho_logo)
        imagem_logo = imagem_logo.resize((130, 90))

        self.logo_img = ImageTk.PhotoImage(imagem_logo)

        logo = tb.Label(
            self.conteudo,
            image=self.logo_img
        )

        logo.place(
            relx=0.98,
            rely=0.03,
            anchor="ne"
        )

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
