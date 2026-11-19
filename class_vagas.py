
import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from conexao import ConexaoDB

db = ConexaoDB()


class TelaVagas(tb.Frame):

    def __init__(self, master):
        super().__init__(master)

        tb.Label(
            self,
            text="Mapa de Vagas",
            font=("Segoe UI", 22, "bold"),
            bootstyle="primary"
        ).pack(anchor=W, pady=(0, 5))

        tb.Label(
            self,
            text="Acompanhe a ocupação do estacionamento.",
            bootstyle="secondary"
        ).pack(anchor=W, pady=(0, 15))

        # Indicadores
        indicadores = tb.Frame(self)
        indicadores.pack(fill=X, pady=(0, 15))

        self.total_label = tb.Label(
            indicadores,
            text="Total: 40",
            font=("Segoe UI", 12, "bold")
        )
        self.total_label.pack(side=LEFT, padx=10)

        self.livres_label = tb.Label(
            indicadores,
            text="Livres: 40",
            font=("Segoe UI", 12, "bold"),
            bootstyle="success"
        )
        self.livres_label.pack(side=LEFT, padx=10)

        self.ocupadas_label = tb.Label(
            indicadores,
            text="Ocupadas: 0",
            font=("Segoe UI", 12, "bold"),
            bootstyle="danger"
        )
        self.ocupadas_label.pack(side=LEFT, padx=10)

        tb.Button(
            indicadores,
            text="Atualizar",
            bootstyle="info",
            command=self.carregar_vagas
        ).pack(side=RIGHT, padx=5)

        # Área de rolagem
        area = tb.Frame(self)
        area.pack(fill=BOTH, expand=True)

        self.canvas = tb.Canvas(
            area,
            highlightthickness=0
        )
        self.canvas.pack(side=LEFT, fill=BOTH, expand=True)

        barra = tb.Scrollbar(
            area,
            orient=VERTICAL,
            command=self.canvas.yview
        )
        barra.pack(side=RIGHT, fill=Y)

        self.canvas.configure(
            yscrollcommand=barra.set
        )

        # Grade dentro do Canvas
        self.grade = tb.Frame(self.canvas)

        self.janela_grade = self.canvas.create_window(
            (0, 0),
            window=self.grade,
            anchor="nw"
        )

        self.grade.bind(
            "<Configure>",
            self.atualizar_rolagem
        )

        self.canvas.bind(
            "<Configure>",
            self.ajustar_largura
        )

        # Rodinha do mouse
        self.canvas.bind_all(
            "<MouseWheel>",
            self.rolar_mouse
        )

        for coluna in range(5):
            self.grade.columnconfigure(coluna, weight=1)

        self.carregar_vagas()

    def atualizar_rolagem(self, evento=None):
        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def ajustar_largura(self, evento):
        self.canvas.itemconfigure(
            self.janela_grade,
            width=evento.width
        )

    def rolar_mouse(self, evento):
        if self.winfo_ismapped():
            self.canvas.yview_scroll(
                int(-evento.delta / 120),
                "units"
            )

    def carregar_vagas(self):

        con = db.conectar()

        if con is None:
            messagebox.showerror(
                "Erro",
                "Falha na conexão com o banco de dados."
            )
            return

        try:
            cur = con.cursor()

            cur.execute("""
                SELECT
                    vg.codigo,
                    ve.placa,
                    ve.modelo
                FROM vaga vg
                LEFT JOIN movimento m
                    ON vg.codigo = m.vaga_utilizada
                    AND m.data_saida IS NULL
                LEFT JOIN veiculo ve
                    ON m.veiculo_id = ve.id
                ORDER BY vg.codigo
            """)

            vagas = cur.fetchall()
            cur.close()

            for widget in self.grade.winfo_children():
                widget.destroy()

            ocupadas = 0

            for i, vaga in enumerate(vagas):

                codigo = vaga[0]
                placa = vaga[1]
                modelo = vaga[2]

                linha = i // 5
                coluna = i % 5

                if placa:
                    estilo = "danger"
                    status = "OCUPADA"
                    ocupadas += 1
                    informacao = f"{placa}\n{modelo}"

                else:
                    estilo = "success"
                    status = "LIVRE"
                    informacao = "Disponível"

                cartao = tb.Frame(
                    self.grade,
                    bootstyle=estilo,
                    padding=8
                )

                cartao.grid(
                    row=linha,
                    column=coluna,
                    padx=6,
                    pady=6,
                    sticky=NSEW
                )

                tb.Label(
                    cartao,
                    text=codigo,
                    font=("Segoe UI", 14, "bold"),
                    bootstyle=f"inverse-{estilo}"
                ).pack()

                tb.Label(
                    cartao,
                    text=status,
                    font=("Segoe UI", 10, "bold"),
                    bootstyle=f"inverse-{estilo}"
                ).pack(pady=3)

                tb.Label(
                    cartao,
                    text=informacao,
                    font=("Segoe UI", 9),
                    bootstyle=f"inverse-{estilo}",
                    justify=CENTER,
                    wraplength=140
                ).pack()

            total = len(vagas)
            livres = total - ocupadas

            self.total_label.config(
                text=f"Total: {total}"
            )

            self.livres_label.config(
                text=f"Livres: {livres}"
            )

            self.ocupadas_label.config(
                text=f"Ocupadas: {ocupadas}"
            )

            self.atualizar_rolagem()

        except Exception as erro:
            messagebox.showerror(
                "Erro",
                f"Não foi possível carregar as vagas:\n{erro}"
            )

        finally:
            con.close()
