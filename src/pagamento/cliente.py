"""Cliente/serviço que usa `PagamentoFactory` para processar pagamentos.

O cliente está desacoplado dos produtos concretos, dependendo apenas
das abstrações e da fábrica.
"""

from __future__ import annotations

from .factories import PagamentoFactory


def processar_pagamento(factory: PagamentoFactory, metodo: str, valor: float, **kwargs):
    """Cria e processa um pagamento através da fábrica informada."""
    pagamento = factory.criar_pagamento(metodo, **kwargs)
    pagamento.pagar(valor)
    return pagamento

