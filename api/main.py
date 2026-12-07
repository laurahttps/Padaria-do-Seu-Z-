from datetime import date

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from database import conectar, criar_tabelas
from models import PedidoEntrada, StatusEntrada

app = FastAPI(title="API de Pedidos - Padaria do Seu Zé")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

criar_tabelas()


@app.get("/")
def inicio():
    return {"mensagem": "API da Padaria do Seu Zé funcionando!"}


@app.post("/pedidos", status_code=201)
def criar_pedido(pedido: PedidoEntrada):
    if pedido.data_entrega < date.today():
        raise HTTPException(status_code=400, detail="A data de entrega não pode ser no passado.")

    with conectar() as conexao:
        cursor = conexao.execute(
            """
            INSERT INTO pedidos
                (nome_completo, telefone, email, tipo_pedido, sabor,
                 tamanho, data_entrega, observacoes, orcamento)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                pedido.nome_completo, pedido.telefone, pedido.email,
                pedido.tipo_pedido, pedido.sabor, pedido.tamanho,
                pedido.data_entrega.isoformat(), pedido.observacoes, pedido.orcamento,
            ),
        )
        novo_id = cursor.lastrowid
    return buscar_pedido(novo_id)


@app.get("/pedidos")
def listar_pedidos(status: str | None = None):
    with conectar() as conexao:
        if status:
            linhas = conexao.execute(
                "SELECT * FROM pedidos WHERE status = ? ORDER BY data_entrega", (status,)
            ).fetchall()
        else:
            linhas = conexao.execute("SELECT * FROM pedidos ORDER BY data_entrega").fetchall()
    return [dict(linha) for linha in linhas]


@app.get("/pedidos/{pedido_id}")
def buscar_pedido(pedido_id: int):
    with conectar() as conexao:
        linha = conexao.execute("SELECT * FROM pedidos WHERE id = ?", (pedido_id,)).fetchone()
    if linha is None:
        raise HTTPException(status_code=404, detail="Pedido não encontrado.")
    return dict(linha)


@app.patch("/pedidos/{pedido_id}/status")
def atualizar_status(pedido_id: int, novo: StatusEntrada):
    with conectar() as conexao:
        cursor = conexao.execute(
            "UPDATE pedidos SET status = ? WHERE id = ?", (novo.status, pedido_id)
        )
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Pedido não encontrado.")
    return buscar_pedido(pedido_id)


@app.delete("/pedidos/{pedido_id}", status_code=204)
def apagar_pedido(pedido_id: int):
    with conectar() as conexao:
        cursor = conexao.execute("DELETE FROM pedidos WHERE id = ?", (pedido_id,))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Pedido não encontrado.")


@app.get("/relatorios/por-tipo")
def relatorio_por_tipo():
    with conectar() as conexao:
        linhas = conexao.execute(
            """
            SELECT tipo_pedido,
                   COUNT(*)                 AS quantidade,
                   ROUND(AVG(orcamento), 2) AS orcamento_medio
            FROM pedidos
            WHERE status != 'cancelado'
            GROUP BY tipo_pedido
            ORDER BY quantidade DESC
            """
        ).fetchall()
    return [dict(linha) for linha in linhas]
