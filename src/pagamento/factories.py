"""Fábricas (Creators) do sistema de pagamento usando Factory Method.

- `PagamentoFactory` define o método de criação `criar_pagamento`.
- `FactoryPagamentoOnline` e `FactoryPagamentoOffline` decidem, com base
  em parâmetros, qual produto concreto instanciar.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from .base import Pagamento, PagamentoCartao, PagamentoBoleto, PagamentoPix


class PagamentoFactory(ABC):
    """Fábrica abstrata que declara o Factory Method.

    O método `criar_pagamento` retorna um objeto que implementa `Pagamento`.
    Subclasses podem decidir qual tipo concreto instanciar com base nos
    parâmetros fornecidos pelo cliente.
    """

    @abstractmethod
    def criar_pagamento(self, metodo: str, **kwargs) -> Pagamento:
        """Cria um pagamento para o `metodo` solicitado."""


class FactoryPagamentoOnline(PagamentoFactory):
    """Fábrica para meios de pagamento considerados online.

    Suporta `cartao` e `pix`. Pode receber dados adicionais via `kwargs`.
    """

    def criar_pagamento(self, metodo: str, **kwargs) -> Pagamento:
        metodo_norm = metodo.strip().lower()
        if metodo_norm == "cartao":
            return PagamentoCartao(
                numero_cartao=kwargs.get("numero_cartao"),
                titular=kwargs.get("titular"),
            )
        if metodo_norm == "pix":
            chave = kwargs.get("chave_pix") or kwargs.get("chave") or "email@example.com"
            return PagamentoPix(chave_pix=chave)
        raise ValueError(f"Método de pagamento online não suportado: {metodo}")


class FactoryPagamentoOffline(PagamentoFactory):
    """Fábrica para meios de pagamento considerados offline.

    Suporta `boleto`. Pode receber dados adicionais via `kwargs`.
    """

    def criar_pagamento(self, metodo: str, **kwargs) -> Pagamento:
        metodo_norm = metodo.strip().lower()
        if metodo_norm == "boleto":
            return PagamentoBoleto(codigo_barras=kwargs.get("codigo_barras"))
        raise ValueError(f"Método de pagamento offline não suportado: {metodo}")

