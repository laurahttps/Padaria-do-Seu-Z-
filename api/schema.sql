CREATE TABLE IF NOT EXISTS pedidos (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_completo TEXT    NOT NULL,
    telefone      TEXT,
    email         TEXT    NOT NULL,
    tipo_pedido   TEXT    NOT NULL CHECK (tipo_pedido IN ('bolo', 'torta', 'salgados')),
    sabor         TEXT,
    tamanho       TEXT    CHECK (tamanho IN ('pequeno', 'medio', 'grande')),
    data_entrega  TEXT    NOT NULL,
    observacoes   TEXT,
    orcamento     REAL    CHECK (orcamento >= 0),
    status        TEXT    NOT NULL DEFAULT 'recebido'
                  CHECK (status IN ('recebido', 'em_preparo', 'pronto', 'entregue', 'cancelado')),
    criado_em     TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
);
