import mysql.connector
from tkinter import messagebox

class conexaoDB:
    def __init__(self, host="localhost", user="root", password="root",
                 database="estacionamento", port=3306):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port

    def conectar(self):
        try:
            return mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port
            )
        except mysql.connector.Error as erro:
            print("Erro na conexão:", erro)
            return None
