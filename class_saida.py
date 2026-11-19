import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from conexao import ConexaoDB

db = ConexaoDB()
VALOR_HORA = 8.00  # Altere para o valor cobrado por hora no estacionamento.

class TelaSaida(tb.Frame):
    def __init__(self, master):
        super().__init__(master)
        tb.Label(self, text="Registrar saída", font=("Segoe UI", 20, "bold"),
                 bootstyle="primary").pack(anchor=W, pady=(0, 15))

        form = tb.Labelframe(self, text="Localizar veículo", padding=18)
        form.pack(fill=X)
        tb.Label(form, text="Placa do veículo").grid(row=0, column=0, sticky=W, padx=(0, 12), pady=8)
        self.placa = tb.Entry(form, width=25)
        self.placa.grid(row=0, column=1, sticky=W, pady=8)

        botoes = tb.Frame(self)
        botoes.pack(pady=15)
        tb.Button(botoes, text="Consultar", bootstyle="info",
                  command=self.consultar).pack(side=LEFT, padx=5)
        tb.Button(botoes, text="Confirmar saída", bootstyle="success",
                  command=self.registrar_saida).pack(side=LEFT, padx=5)

        self.resultado = tb.Label(self, text="Digite a placa para consultar a entrada em aberto.",
                                  font=("Segoe UI", 12), justify=LEFT)
        self.resultado.pack(anchor=W, pady=15)
        self.movimento_id = None
        self.valor_calculado = 0
        self.mensalista = False

    def consultar(self):
        placa = self.placa.get().strip().upper()
        if not placa:
            messagebox.showwarning("Atenção", "Informe a placa.")
            return
        con = db.conectar()
        if con is None:
            messagebox.showerror("Erro", "Falha na conexão com o banco.")
            return
        try:
            cur = con.cursor()
            cur.execute("""
                SELECT m.id, m.data_entrada, c.nome, c.vaga_exclusiva,
                       c.mensalidade
                FROM movimento m
                JOIN veiculo v ON v.id=m.veiculo_id
                JOIN cliente c ON c.id=v.cliente_id
                WHERE v.placa=%s AND m.data_saida IS NULL
                ORDER BY m.data_entrada DESC LIMIT 1
            """, (placa,))
            dados = cur.fetchone()
            if not dados:
                self.movimento_id = None
                self.resultado.config(text="Nenhuma entrada em aberto encontrada para essa placa.")
                return

            self.movimento_id = dados[0]
            entrada = dados[1]
            nome = dados[2]
            vaga = dados[3]
            mensalidade = dados[4]
            self.mensalista = bool(vaga and mensalidade)
            cur.execute("SELECT TIMESTAMPDIFF(MINUTE, %s, NOW())", (entrada,))
            minutos = cur.fetchone()[0] or 0
            horas = max(1, (minutos + 59) // 60)
            self.valor_calculado = 0 if self.mensalista else horas * VALOR_HORA
            tipo = f"Vaga mensal exclusiva: {vaga}" if self.mensalista else f"Tempo aproximado: {horas} hora(s)"
            cobranca = "Coberto pela mensalidade" if self.mensalista else f"Valor: R$ {self.valor_calculado:.2f}"
            self.resultado.config(
                text=f"Cliente: {nome}\nPlaca: {placa}\nEntrada: {entrada}\n{tipo}\n{cobranca}"
            )
        except Exception as erro:
            messagebox.showerror("Erro", str(erro))
        finally:
            con.close()

    def registrar_saida(self):
        if self.movimento_id is None:
            messagebox.showwarning("Atenção", "Consulte uma placa com entrada em aberto primeiro.")
            return
        if not messagebox.askyesno("Confirmar", "Deseja confirmar a saída deste veículo?"):
            return
        con = db.conectar()
        if con is None:
            messagebox.showerror("Erro", "Falha na conexão com o banco.")
            return
        try:
            cur = con.cursor()
            cur.execute(
                "UPDATE movimento SET data_saida=NOW(), valor_pago=%s WHERE id=%s AND data_saida IS NULL",
                (self.valor_calculado, self.movimento_id)
            )
            if cur.rowcount == 0:
                messagebox.showwarning("Atenção", "Essa saída já foi registrada.")
                return
            con.commit()
            messagebox.showinfo("Sucesso", f"Saída registrada. Valor: R$ {self.valor_calculado:.2f}")
            self.movimento_id = None
            self.placa.delete(0, END)
            self.resultado.config(text="Digite a placa para consultar a entrada em aberto.")
        except Exception as erro:
            messagebox.showerror("Erro", str(erro))
        finally:
            con.close()
