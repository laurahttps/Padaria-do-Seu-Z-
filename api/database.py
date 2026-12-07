import sqlite3
from pathlib import Path

PASTA = Path(__file__).parent
BANCO = PASTA / "padaria.db"


def conectar():
    conexao = sqlite3.connect(BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabelas():
    with conectar() as conexao:
        conexao.executescript((PASTA / "schema.sql").read_text(encoding="utf-8"))
