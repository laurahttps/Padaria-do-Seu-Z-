from datetime import date
from typing import Literal, Optional

from pydantic import BaseModel, EmailStr, Field


class PedidoEntrada(BaseModel):
    nome_completo: str = Field(min_length=3)
    telefone: Optional[str] = None
    email: EmailStr
    tipo_pedido: Literal["bolo", "torta", "salgados"]
    sabor: Optional[str] = None
    tamanho: Optional[Literal["pequeno", "medio", "grande"]] = None
    data_entrega: date
    observacoes: Optional[str] = None
    orcamento: Optional[float] = Field(default=None, ge=0)


class StatusEntrada(BaseModel):
    status: Literal["recebido", "em_preparo", "pronto", "entregue", "cancelado"]
