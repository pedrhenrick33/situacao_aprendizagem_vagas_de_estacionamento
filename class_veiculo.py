
import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
from conexao import ConexaoDB

db = ConexaoDB()


class TelaVeiculo(tb.Frame):
    def __init__(self, master):
        super().__init__(master)

        tb.Label(
            self,
            text="Registrar veículo",
            font=("Segoe UI", 20, "bold"),
            bootstyle="primary"
        ).pack(anchor=W, pady=(0, 15))

        form = tb.Labelframe(self, text="Dados do veículo", padding=18)
        form.pack(fill=X)
        form.columnconfigure(1, weight=1)

        rotulos = ["Placa", "Modelo", "Marca", "Cor", "CPF do cliente"]
        self.entradas = {}

        for i, rotulo in enumerate(rotulos):
            tb.Label(form, text=rotulo).grid(
                row=i, column=0, sticky=W, pady=7, padx=(0, 12)
            )

            entrada = tb.Entry(form)
            entrada.grid(row=i, column=1, sticky=EW, pady=7)
            self.entradas[rotulo] = entrada

        botoes = tb.Frame(self)
        botoes.pack(pady=18)

        tb.Button(
            botoes,
            text="Registrar entrada",
            bootstyle="success",
            command=self.registrar
        ).pack(side=LEFT, padx=5)

        tb.Button(
            botoes,
            text="Pesquisar por placa",
            bootstyle="info",
            command=self.pesquisar
        ).pack(side=LEFT, padx=5)

        tb.Button(
            botoes,
            text="Limpar",
            bootstyle="secondary",
            command=self.limpar
        ).pack(side=LEFT, padx=5)

        tb.Label(
            self,
            text="A entrada cria um registro de permanência em aberto.",
            bootstyle="secondary"
        ).pack(anchor=W)

    def registrar(self):
        placa = self.entradas["Placa"].get().strip().upper()
        modelo = self.entradas["Modelo"].get().strip()
        marca = self.entradas["Marca"].get().strip()
        cor = self.entradas["Cor"].get().strip()
        cpf = self.entradas["CPF do cliente"].get().strip()

        if not placa or not modelo or not marca or not cpf:
            messagebox.showwarning(
                "Atenção",
                "Preencha placa, modelo, marca e CPF do cliente."
            )
            return

        con = db.conectar()

        if con is None:
            messagebox.showerror("Erro", "Falha na conexão com o banco.")
            return

        try:
            cur = con.cursor()

            # Localizar cliente
            cur.execute(
                "SELECT id, vaga_exclusiva FROM cliente WHERE cpf=%s",
                (cpf,)
            )

            cliente = cur.fetchone()

            if not cliente:
                messagebox.showwarning(
                    "Atenção",
                    "Cliente não cadastrado. Cadastre-o primeiro."
                )
                return

            # Localizar ou cadastrar veículo
            cur.execute(
                "SELECT id FROM veiculo WHERE placa=%s",
                (placa,)
            )

            veiculo = cur.fetchone()

            if veiculo:
                veiculo_id = veiculo[0]

                cur.execute("""
                    UPDATE veiculo
                    SET modelo=%s, marca=%s, cor=%s, cliente_id=%s
                    WHERE id=%s
                """, (modelo, marca, cor, cliente[0], veiculo_id))

            else:
                cur.execute("""
                    INSERT INTO veiculo
                    (placa, modelo, marca, cor, cliente_id)
                    VALUES (%s, %s, %s, %s, %s)
                """, (placa, modelo, marca, cor, cliente[0]))

                veiculo_id = cur.lastrowid

            # Verificar entrada anterior em aberto
            cur.execute("""
                SELECT id FROM movimento
                WHERE veiculo_id=%s AND data_saida IS NULL
            """, (veiculo_id,))

            if cur.fetchone():
                con.rollback()
                messagebox.showwarning(
                    "Atenção",
                    "Esse veículo já possui uma entrada em aberto."
                )
                return

            # Verificar vaga exclusiva ou procurar vaga livre
            vaga_exclusiva = cliente[1]

            if vaga_exclusiva:
                cur.execute(
                    "SELECT codigo FROM vaga WHERE codigo=%s",
                    (vaga_exclusiva,)
                )

                if not cur.fetchone():
                    con.rollback()
                    messagebox.showwarning(
                        "Atenção",
                        f"A vaga exclusiva {vaga_exclusiva} não está cadastrada."
                    )
                    return

                cur.execute("""
                    SELECT id FROM movimento
                    WHERE vaga_utilizada=%s AND data_saida IS NULL
                """, (vaga_exclusiva,))

                if cur.fetchone():
                    con.rollback()
                    messagebox.showwarning(
                        "Atenção",
                        f"A vaga exclusiva {vaga_exclusiva} já está ocupada."
                    )
                    return

                vaga = vaga_exclusiva

            else:
                cur.execute("""
                    SELECT vg.codigo
                    FROM vaga vg
                    WHERE NOT EXISTS (
                        SELECT 1
                        FROM movimento m
                        WHERE m.vaga_utilizada=vg.codigo
                        AND m.data_saida IS NULL
                    )
                    ORDER BY vg.codigo
                    LIMIT 1
                """)

                resultado = cur.fetchone()

                if not resultado:
                    con.rollback()
                    messagebox.showwarning(
                        "Estacionamento cheio",
                        "Não existem vagas disponíveis."
                    )
                    return

                vaga = resultado[0]

            # Registrar entrada
            cur.execute("""
                INSERT INTO movimento
                (veiculo_id, data_entrada, vaga_utilizada)
                VALUES (%s, NOW(), %s)
            """, (veiculo_id, vaga))

            con.commit()

            messagebox.showinfo(
                "Sucesso",
                f"Entrada registrada com sucesso!\nVaga utilizada: {vaga}"
            )

            self.limpar()

        except Exception as erro:
            con.rollback()
            messagebox.showerror("Erro", str(erro))

        finally:
            con.close()

    def pesquisar(self):
        placa = self.entradas["Placa"].get().strip().upper()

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
                SELECT v.placa, v.modelo, v.marca, v.cor, c.cpf
                FROM veiculo v
                INNER JOIN cliente c ON v.cliente_id = c.id
                WHERE v.placa=%s
            """, (placa,))

            veiculo = cur.fetchone()

            if not veiculo:
                messagebox.showwarning(
                    "Atenção",
                    "Veículo não encontrado."
                )
                return

            for chave, dado in zip(
                ["Placa", "Modelo", "Marca", "Cor", "CPF do cliente"],
                veiculo
            ):
                self.entradas[chave].delete(0, END)
                self.entradas[chave].insert(0, dado or "")

        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

        finally:
            con.close()

    def limpar(self):
        for entrada in self.entradas.values():
            entrada.delete(0, END)
